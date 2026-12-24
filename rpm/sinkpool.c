/* SPDX-License-Identifier: LGPL-2.1-or-later
 *
 * droideglsink offers a pool of exactly 2 system memory buffers. Qt keeps one on
 * screen and the sink may hold the other, so on a flushing seek the converter in
 * front of the sink waits for a buffer while the application thread waits for the
 * converter: the application hangs. Hardware decoded video uses the codec's own
 * queue and is not concerned.
 *
 * Wrap propose_allocation of the sink class, in memory only, so that the pool may
 * grow to SINK_POOL_MAX buffers. Called when a decoder or dvdspu leaves NULL, that
 * is before any allocation is negotiated through it.
 */
#include <gst/gst.h>
#include <gst/base/gstbasesink.h>
#include "sinkpool.h"

#define SINK_POOL_MAX 6

static gboolean (*original) (GstBaseSink * sink, GstQuery * query);

static gboolean
sink_pool_propose_allocation (GstBaseSink * sink, GstQuery * query)
{
  GstCaps *caps = NULL;
  GstCapsFeatures *features;
  guint i;

  if (!original (sink, query))
    return FALSE;

  gst_query_parse_allocation (query, &caps, NULL);
  if (!caps || gst_caps_is_any (caps) || gst_caps_is_empty (caps))
    return TRUE;
  features = gst_caps_get_features (caps, 0);
  if (features && !gst_caps_features_is_equal (features,
          GST_CAPS_FEATURES_MEMORY_SYSTEM_MEMORY))
    return TRUE;

  for (i = 0; i < gst_query_get_n_allocation_pools (query); i++) {
    GstBufferPool *pool = NULL;
    guint size, min, max;

    gst_query_parse_nth_allocation_pool (query, i, &pool, &size, &min, &max);
    if (max != 0 && max < SINK_POOL_MAX) {
      gst_query_set_nth_allocation_pool (query, i, pool, size, min,
          SINK_POOL_MAX);
      GST_INFO_OBJECT (sink, "pool maximum raised from %u to %u", max,
          SINK_POOL_MAX);
    }
    if (pool)
      gst_object_unref (pool);
  }
  return TRUE;
}

void
sink_pool_fix_install (void)
{
  static GMutex lock;
  GType type = g_type_from_name ("GstDroidEglSink");
  gpointer klass;

  if (!type || !g_type_is_a (type, GST_TYPE_BASE_SINK))
    return;
  klass = g_type_class_ref (type);
  g_mutex_lock (&lock);
  if (!original && GST_BASE_SINK_CLASS (klass)->propose_allocation) {
    original = GST_BASE_SINK_CLASS (klass)->propose_allocation;
    GST_BASE_SINK_CLASS (klass)->propose_allocation =
        sink_pool_propose_allocation;
  }
  g_mutex_unlock (&lock);
  /* the class reference is kept on purpose: the override must stay */
}
