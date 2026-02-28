# SNMP MIB module (CISCO-MPLS-TE-STD-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MPLS-TE-STD-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:06 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(mplsTunnelARHopListIndex,
 mplsTunnelAdminStatus,
 mplsTunnelEgressLSRId,
 mplsTunnelIndex,
 mplsTunnelIngressLSRId,
 mplsTunnelInstance,
 mplsTunnelName,
 mplsTunnelOperStatus) = mibBuilder.importSymbols(
    "MPLS-TE-STD-MIB",
    "mplsTunnelARHopListIndex",
    "mplsTunnelAdminStatus",
    "mplsTunnelEgressLSRId",
    "mplsTunnelIndex",
    "mplsTunnelIngressLSRId",
    "mplsTunnelInstance",
    "mplsTunnelName",
    "mplsTunnelOperStatus")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

cmplsTeStdExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 738)
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIB.setRevisions(
        ("2016-08-05 00:00",
         "2012-02-22 00:00",
         "2011-10-04 00:00",
         "2011-01-07 00:00",
         "2010-10-20 00:00",
         "2010-09-23 00:00",
         "2010-05-27 00:00")
    )
if mibBuilder.loadTexts:
    cmplsTeStdExtMIB.setLastUpdated("201608050000Z")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIB.setDescription("This MIB module contains Cisco specific managed object definitions for MPLS Traffic Engineering (TE), not contained in MPLS-TE-STD-MIB. The auto bandwidth feature enables MPLS TE Tunnels to adapt automatically their bandwidth to their actual load.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CmplsTeTunnelDiag(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknonw", 1),
          ("bfdSessionBringupTimeout", 2))
    )

    if mibBuilder.loadTexts:
        description = "A common TE diagnostic code - unknown: failure reason unknown - bfdSessionBringupTimeout: BFD session failed to come up before timeout"


class CmplsTunnelBWPercent(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A fraction of the bandwidth expressed in percentage."


# MIB Managed Objects in the order of their OIDs

_CmplsTeStdExtMIBNotifs_ObjectIdentity = ObjectIdentity
cmplsTeStdExtMIBNotifs = _CmplsTeStdExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 0)
)
_CmplsTeStdExtMIBObjects_ObjectIdentity = ObjectIdentity
cmplsTeStdExtMIBObjects = _CmplsTeStdExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1)
)
_CmplsTunnelAutoBWTable_Object = MibTable
cmplsTunnelAutoBWTable = _CmplsTunnelAutoBWTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1)
)
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWTable.setDescription("This table is used in order to manage auto bandwidth data. This table is sparse dependent on the mplsTunnelTable. An entry in this table exists for each mplsTunnelEntry with a mplsTunnelRole of 'head' or 'headTail'. Each row contains auto-bandwidth data for the tunnel identified by the indexes defined later. An entry is created as soon as a 'head' or 'headTail' MPLS TE tunnel is configured in the system.")
_CmplsTunnelAutoBWEntry_Object = MibTableRow
cmplsTunnelAutoBWEntry = _CmplsTunnelAutoBWEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1)
)
cmplsTunnelAutoBWEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
)
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWEntry.setDescription("A conceptual row in cmplsTunnelAutoBWTable. There is an entry in this table for each MPLS-TE tunnel with mplsTunnelRole equals to 'head' or 'headTail'.")


class _CmplsTunnelAutoBWStatus_Type(Integer32):
    """Custom type cmplsTunnelAutoBWStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("autoBWDisabled", 1),
          ("autoBWEnabled", 2),
          ("autoBWCollectOnlyMode", 3))
    )


_CmplsTunnelAutoBWStatus_Type.__name__ = "Integer32"
_CmplsTunnelAutoBWStatus_Object = MibTableColumn
cmplsTunnelAutoBWStatus = _CmplsTunnelAutoBWStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 1),
    _CmplsTunnelAutoBWStatus_Type()
)
cmplsTunnelAutoBWStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWStatus.setDescription("This object indicates the operational status [or mode] of the auto bandwidth algorithm: - autoBWDisabled: The auto-bandwidth algorithm is not running; - autoBWEnabled: The auto-bandwidth algorithm is running; - autoBWCollectOnlyMode: The auto-bandwidth algorithm is running, but the bandwidth applications are disabled;")


class _CmplsTunnelAutoBWMin_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWMin based on Unsigned32"""
    defaultValue = 0


_CmplsTunnelAutoBWMin_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWMin_Object = MibTableColumn
cmplsTunnelAutoBWMin = _CmplsTunnelAutoBWMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 2),
    _CmplsTunnelAutoBWMin_Type()
)
cmplsTunnelAutoBWMin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWMin.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWMin.setUnits("kbps")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWMin.setDescription("This object specifies the minimum bandwidth that the auto-bandwidth algorithm can apply to a tunnel when the adjustment threshold is overcome. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWMax_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWMax based on Unsigned32"""
    defaultValue = 100


_CmplsTunnelAutoBWMax_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWMax_Object = MibTableColumn
cmplsTunnelAutoBWMax = _CmplsTunnelAutoBWMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 3),
    _CmplsTunnelAutoBWMax_Type()
)
cmplsTunnelAutoBWMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWMax.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWMax.setUnits("kbps")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWMax.setDescription("This object specifies the maximum bandwidth that the auto-bandwidth algorithm can apply to a tunnel when the adjustment threshold is overcome. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWAdjThreshPercs_Type(CmplsTunnelBWPercent):
    """Custom type cmplsTunnelAutoBWAdjThreshPercs based on CmplsTunnelBWPercent"""
    defaultValue = 10


_CmplsTunnelAutoBWAdjThreshPercs_Type.__name__ = "CmplsTunnelBWPercent"
_CmplsTunnelAutoBWAdjThreshPercs_Object = MibTableColumn
cmplsTunnelAutoBWAdjThreshPercs = _CmplsTunnelAutoBWAdjThreshPercs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 4),
    _CmplsTunnelAutoBWAdjThreshPercs_Type()
)
cmplsTunnelAutoBWAdjThreshPercs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWAdjThreshPercs.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWAdjThreshPercs.setDescription("This object specifies the adjustment threshold percentage that needs to be overcome in order to trigger a new bandwidth application. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWAdjThreshBW_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWAdjThreshBW based on Unsigned32"""
    defaultValue = 10


_CmplsTunnelAutoBWAdjThreshBW_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWAdjThreshBW_Object = MibTableColumn
cmplsTunnelAutoBWAdjThreshBW = _CmplsTunnelAutoBWAdjThreshBW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 5),
    _CmplsTunnelAutoBWAdjThreshBW_Type()
)
cmplsTunnelAutoBWAdjThreshBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWAdjThreshBW.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWAdjThreshBW.setUnits("kbps")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWAdjThreshBW.setDescription("This object specifies the adjustment threshold bandwidth that needs to be overcome in order to trigger a new bandwidth application. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWOverflowThreshPercs_Type(CmplsTunnelBWPercent):
    """Custom type cmplsTunnelAutoBWOverflowThreshPercs based on CmplsTunnelBWPercent"""
    defaultValue = 10


_CmplsTunnelAutoBWOverflowThreshPercs_Type.__name__ = "CmplsTunnelBWPercent"
_CmplsTunnelAutoBWOverflowThreshPercs_Object = MibTableColumn
cmplsTunnelAutoBWOverflowThreshPercs = _CmplsTunnelAutoBWOverflowThreshPercs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 6),
    _CmplsTunnelAutoBWOverflowThreshPercs_Type()
)
cmplsTunnelAutoBWOverflowThreshPercs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowThreshPercs.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowThreshPercs.setDescription("This object specifies the adjustment threshold percentage that needs to be overcome in order to trigger an overflow occurrence. If the application period has not completed when a cmplsTunnelAutoBWOverflowLimit overflow has occurred, a new bandwidth will be applied. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWOverflowThreshBW_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWOverflowThreshBW based on Unsigned32"""
    defaultValue = 10


_CmplsTunnelAutoBWOverflowThreshBW_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWOverflowThreshBW_Object = MibTableColumn
cmplsTunnelAutoBWOverflowThreshBW = _CmplsTunnelAutoBWOverflowThreshBW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 7),
    _CmplsTunnelAutoBWOverflowThreshBW_Type()
)
cmplsTunnelAutoBWOverflowThreshBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowThreshBW.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowThreshBW.setUnits("kbps")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowThreshBW.setDescription("This object specifies the adjustment threshold bandwidth that needs to be overcome in order to trigger an overflow occurrence. If the application period has not completed when a cmplsTunnelAutoBWOverflowLimit overflow has occurred, a new bandwidth will be applied. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWOverflowLimit_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWOverflowLimit based on Unsigned32"""
    defaultValue = 1


_CmplsTunnelAutoBWOverflowLimit_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWOverflowLimit_Object = MibTableColumn
cmplsTunnelAutoBWOverflowLimit = _CmplsTunnelAutoBWOverflowLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 8),
    _CmplsTunnelAutoBWOverflowLimit_Type()
)
cmplsTunnelAutoBWOverflowLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowLimit.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowLimit.setDescription("This object specifies the number of consecutive collections exceeding overflow threshold. If the application period has not completed when a cmplsTunnelAutoBWOverflowLimit overflow has occurred, a new bandwidth will be applied. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWUnderflowThreshPercs_Type(CmplsTunnelBWPercent):
    """Custom type cmplsTunnelAutoBWUnderflowThreshPercs based on CmplsTunnelBWPercent"""
    defaultValue = 10


_CmplsTunnelAutoBWUnderflowThreshPercs_Type.__name__ = "CmplsTunnelBWPercent"
_CmplsTunnelAutoBWUnderflowThreshPercs_Object = MibTableColumn
cmplsTunnelAutoBWUnderflowThreshPercs = _CmplsTunnelAutoBWUnderflowThreshPercs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 9),
    _CmplsTunnelAutoBWUnderflowThreshPercs_Type()
)
cmplsTunnelAutoBWUnderflowThreshPercs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowThreshPercs.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowThreshPercs.setDescription("This object specifies the adjustment threshold percentage that needs to be overcome in order to trigger an underflow occurrence. If the application period has not completed when a cmplsTunnelAutoBWUnderflowLimit underflow has occurred, a new bandwidth will be applied. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWUnderflowThreshBW_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWUnderflowThreshBW based on Unsigned32"""
    defaultValue = 1


_CmplsTunnelAutoBWUnderflowThreshBW_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWUnderflowThreshBW_Object = MibTableColumn
cmplsTunnelAutoBWUnderflowThreshBW = _CmplsTunnelAutoBWUnderflowThreshBW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 10),
    _CmplsTunnelAutoBWUnderflowThreshBW_Type()
)
cmplsTunnelAutoBWUnderflowThreshBW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowThreshBW.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowThreshBW.setUnits("kbps")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowThreshBW.setDescription("This object specifies the adjustment threshold bandwidth that needs to be overcome in order to trigger an underflow occurrence. If the application period has not completed when a cmplsTunnelAutoBWUnderflowLimit underflow has occurred, a new bandwidth will be applied. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWUnderflowLimit_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWUnderflowLimit based on Unsigned32"""
    defaultValue = 1


_CmplsTunnelAutoBWUnderflowLimit_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWUnderflowLimit_Object = MibTableColumn
cmplsTunnelAutoBWUnderflowLimit = _CmplsTunnelAutoBWUnderflowLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 11),
    _CmplsTunnelAutoBWUnderflowLimit_Type()
)
cmplsTunnelAutoBWUnderflowLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowLimit.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowLimit.setDescription("This object specifies the number of consecutive collections under the underflow threshold. If the application period has not completed when a cmplsTunnelAutoBWUnderflowLimit underflow has occurred, a new bandwidth will be applied. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWApplicationFrequency_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWApplicationFrequency based on Unsigned32"""
    defaultValue = 300


_CmplsTunnelAutoBWApplicationFrequency_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWApplicationFrequency_Object = MibTableColumn
cmplsTunnelAutoBWApplicationFrequency = _CmplsTunnelAutoBWApplicationFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 12),
    _CmplsTunnelAutoBWApplicationFrequency_Type()
)
cmplsTunnelAutoBWApplicationFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWApplicationFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWApplicationFrequency.setUnits("seconds")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWApplicationFrequency.setDescription("This object specifies the bandwidth application period. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWCollectionFrequency_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWCollectionFrequency based on Unsigned32"""
    defaultValue = 300


_CmplsTunnelAutoBWCollectionFrequency_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWCollectionFrequency_Object = MibTableColumn
cmplsTunnelAutoBWCollectionFrequency = _CmplsTunnelAutoBWCollectionFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 13),
    _CmplsTunnelAutoBWCollectionFrequency_Type()
)
cmplsTunnelAutoBWCollectionFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWCollectionFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWCollectionFrequency.setUnits("seconds")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWCollectionFrequency.setDescription("This object specifies the sampling period for data rates. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWLastAppliedBW_Type = Unsigned32
_CmplsTunnelAutoBWLastAppliedBW_Object = MibTableColumn
cmplsTunnelAutoBWLastAppliedBW = _CmplsTunnelAutoBWLastAppliedBW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 14),
    _CmplsTunnelAutoBWLastAppliedBW_Type()
)
cmplsTunnelAutoBWLastAppliedBW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWLastAppliedBW.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWLastAppliedBW.setUnits("kbps")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWLastAppliedBW.setDescription("This object indicates the last bandwidth applied by the auto-bandwidth algorithm. It will be set to zero if no bandwidth has been applied yet. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWApplications_Type = Counter32
_CmplsTunnelAutoBWApplications_Object = MibTableColumn
cmplsTunnelAutoBWApplications = _CmplsTunnelAutoBWApplications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 15),
    _CmplsTunnelAutoBWApplications_Type()
)
cmplsTunnelAutoBWApplications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWApplications.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWApplications.setDescription("This object indicates the number of auto bandwidths applied. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWLastApplicationTrigger_Type(Integer32):
    """Custom type cmplsTunnelAutoBWLastApplicationTrigger based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("applicationNone", 1),
          ("applicationPeriodic", 2),
          ("applicationManual", 3),
          ("applicationOverflow", 4),
          ("applicationUnderflow", 5))
    )


_CmplsTunnelAutoBWLastApplicationTrigger_Type.__name__ = "Integer32"
_CmplsTunnelAutoBWLastApplicationTrigger_Object = MibTableColumn
cmplsTunnelAutoBWLastApplicationTrigger = _CmplsTunnelAutoBWLastApplicationTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 16),
    _CmplsTunnelAutoBWLastApplicationTrigger_Type()
)
cmplsTunnelAutoBWLastApplicationTrigger.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWLastApplicationTrigger.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWLastApplicationTrigger.setDescription("This object indicates the trigger reason for the last bandwidth application. If mplsTunnelInstance is zero this object will be set to 'applicationNone'. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWOverflowApplications_Type = Counter32
_CmplsTunnelAutoBWOverflowApplications_Object = MibTableColumn
cmplsTunnelAutoBWOverflowApplications = _CmplsTunnelAutoBWOverflowApplications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 17),
    _CmplsTunnelAutoBWOverflowApplications_Type()
)
cmplsTunnelAutoBWOverflowApplications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowApplications.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowApplications.setDescription("This object indicates the number of bandwidth applications due to overflow occurrences. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWOverflowOccurrences_Type = Counter32
_CmplsTunnelAutoBWOverflowOccurrences_Object = MibTableColumn
cmplsTunnelAutoBWOverflowOccurrences = _CmplsTunnelAutoBWOverflowOccurrences_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 18),
    _CmplsTunnelAutoBWOverflowOccurrences_Type()
)
cmplsTunnelAutoBWOverflowOccurrences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowOccurrences.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWOverflowOccurrences.setDescription("This object indicates the number of overflow occurrences since last application period. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWUnderflowApplications_Type = Counter32
_CmplsTunnelAutoBWUnderflowApplications_Object = MibTableColumn
cmplsTunnelAutoBWUnderflowApplications = _CmplsTunnelAutoBWUnderflowApplications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 19),
    _CmplsTunnelAutoBWUnderflowApplications_Type()
)
cmplsTunnelAutoBWUnderflowApplications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowApplications.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowApplications.setDescription("This object indicates the number of bandwidth applications due to underflow occurrences. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWUnderflowOccurrences_Type = Counter32
_CmplsTunnelAutoBWUnderflowOccurrences_Object = MibTableColumn
cmplsTunnelAutoBWUnderflowOccurrences = _CmplsTunnelAutoBWUnderflowOccurrences_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 20),
    _CmplsTunnelAutoBWUnderflowOccurrences_Type()
)
cmplsTunnelAutoBWUnderflowOccurrences.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowOccurrences.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowOccurrences.setDescription("This object indicates the number of underflow occurrences since last application period. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWUnderflowHighestBW_Type = Gauge32
_CmplsTunnelAutoBWUnderflowHighestBW_Object = MibTableColumn
cmplsTunnelAutoBWUnderflowHighestBW = _CmplsTunnelAutoBWUnderflowHighestBW_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 21),
    _CmplsTunnelAutoBWUnderflowHighestBW_Type()
)
cmplsTunnelAutoBWUnderflowHighestBW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowHighestBW.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowHighestBW.setUnits("kbps")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWUnderflowHighestBW.setDescription("This object indicates the highest sample collected during an underflow sequence. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWRequested_Type = Unsigned32
_CmplsTunnelAutoBWRequested_Object = MibTableColumn
cmplsTunnelAutoBWRequested = _CmplsTunnelAutoBWRequested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 22),
    _CmplsTunnelAutoBWRequested_Type()
)
cmplsTunnelAutoBWRequested.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWRequested.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWRequested.setUnits("kpbs")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWRequested.setDescription("This object indicates the bandwidth requested by the auto-bandwidth algorithm. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWSignaled_Type = Unsigned32
_CmplsTunnelAutoBWSignaled_Object = MibTableColumn
cmplsTunnelAutoBWSignaled = _CmplsTunnelAutoBWSignaled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 23),
    _CmplsTunnelAutoBWSignaled_Type()
)
cmplsTunnelAutoBWSignaled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWSignaled.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWSignaled.setUnits("kpbs")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWSignaled.setDescription("This object indicates the bandwidth signaled by the auto-bandwidth algorithm. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWCollectOnlyRequested_Type = Unsigned32
_CmplsTunnelAutoBWCollectOnlyRequested_Object = MibTableColumn
cmplsTunnelAutoBWCollectOnlyRequested = _CmplsTunnelAutoBWCollectOnlyRequested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 24),
    _CmplsTunnelAutoBWCollectOnlyRequested_Type()
)
cmplsTunnelAutoBWCollectOnlyRequested.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWCollectOnlyRequested.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWCollectOnlyRequested.setUnits("kpbs")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWCollectOnlyRequested.setDescription("This object indicates the bandwidth that would have been requested by the auto-bandwidth algorithm if the auto-bandwidth functionality was enabled. If the collect only mode is enabled, the bandwidth change request will not be executed. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWHighest_Type = Unsigned32
_CmplsTunnelAutoBWHighest_Object = MibTableColumn
cmplsTunnelAutoBWHighest = _CmplsTunnelAutoBWHighest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 25),
    _CmplsTunnelAutoBWHighest_Type()
)
cmplsTunnelAutoBWHighest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWHighest.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWHighest.setUnits("kpbs")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWHighest.setDescription("This object indicates the highest bandwidth sampled by the auto-bandwidth algorithm. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTunnelAutoBWCollectedSamples_Type = Counter32
_CmplsTunnelAutoBWCollectedSamples_Object = MibTableColumn
cmplsTunnelAutoBWCollectedSamples = _CmplsTunnelAutoBWCollectedSamples_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 26),
    _CmplsTunnelAutoBWCollectedSamples_Type()
)
cmplsTunnelAutoBWCollectedSamples.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWCollectedSamples.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWCollectedSamples.setDescription("This object indicates the samples collected since the last auto-bandwidth application. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWJitter_Type(Unsigned32):
    """Custom type cmplsTunnelAutoBWJitter based on Unsigned32"""
    defaultValue = 0


_CmplsTunnelAutoBWJitter_Type.__name__ = "Unsigned32"
_CmplsTunnelAutoBWJitter_Object = MibTableColumn
cmplsTunnelAutoBWJitter = _CmplsTunnelAutoBWJitter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 27),
    _CmplsTunnelAutoBWJitter_Type()
)
cmplsTunnelAutoBWJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWJitter.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWJitter.setDescription("This object indicates the auto-bandwidth application jitter. Jitter is the extra time to be added to the application interval the first time the auto bandwidth is applied. If mplsTunnelInstance is zero this object will be set to zero. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")


class _CmplsTunnelAutoBWAppRejectReason_Type(Integer32):
    """Custom type cmplsTunnelAutoBWAppRejectReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("applicationAllowed", 1),
          ("autoBWDisabled", 2),
          ("tunnelIsDown", 3),
          ("tunnelIsFRR", 4),
          ("tunnelIsBackup", 5),
          ("tunnelIsLockDown", 6))
    )


_CmplsTunnelAutoBWAppRejectReason_Type.__name__ = "Integer32"
_CmplsTunnelAutoBWAppRejectReason_Object = MibTableColumn
cmplsTunnelAutoBWAppRejectReason = _CmplsTunnelAutoBWAppRejectReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 1, 1, 28),
    _CmplsTunnelAutoBWAppRejectReason_Type()
)
cmplsTunnelAutoBWAppRejectReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWAppRejectReason.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelAutoBWAppRejectReason.setDescription("This object indicates the reason for the bandwidth application rejection. This object value is not aplicable if cmplsTunnelAutoBWStatus is 'autoBWDisabled'.")
_CmplsTeTunnelReasonTable_Object = MibTable
cmplsTeTunnelReasonTable = _CmplsTeTunnelReasonTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 2)
)
if mibBuilder.loadTexts:
    cmplsTeTunnelReasonTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeTunnelReasonTable.setDescription("This table is used in order to indicate the causes for the notifications.")
_CmplsTeTunnelReasonEntry_Object = MibTableRow
cmplsTeTunnelReasonEntry = _CmplsTeTunnelReasonEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 2, 1)
)
cmplsTeTunnelReasonEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
)
if mibBuilder.loadTexts:
    cmplsTeTunnelReasonEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeTunnelReasonEntry.setDescription("A conceptual row in cmplsTunnelReasonTable.")


class _CmplsTunnelReoptReason_Type(Integer32):
    """Custom type cmplsTunnelReoptReason based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("periodicTimerExpiry", 2),
          ("bandwidthCLIChange", 3),
          ("bandwidthOverflow", 4),
          ("bandwidthUnderflow", 5),
          ("bandwidthAdjustment", 6),
          ("fastReRoute", 7),
          ("cliRequest", 8),
          ("metricTypeChange", 9),
          ("preferredPathExists", 10),
          ("poSwitchoverTrigger", 11),
          ("bandwidthChange", 12),
          ("autoBandwidth", 13),
          ("remergeError", 14),
          ("dueToMaximumMetric", 15),
          ("pathProtectionSwitchover", 16),
          ("iEPEnableReoptimization", 17),
          ("affinityPathVerificationFail", 18),
          ("softPreemption", 19),
          ("preferredTreeExists", 20),
          ("costLimitPathVerificationFail", 21),
          ("linkupReopt", 22),
          ("iEPChange", 23),
          ("poChange", 24),
          ("destChange", 25),
          ("bfdSessionTypeChange", 26))
    )


_CmplsTunnelReoptReason_Type.__name__ = "Integer32"
_CmplsTunnelReoptReason_Object = MibTableColumn
cmplsTunnelReoptReason = _CmplsTunnelReoptReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 2, 1, 1),
    _CmplsTunnelReoptReason_Type()
)
cmplsTunnelReoptReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmplsTunnelReoptReason.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReoptReason.setDescription("This object indicates the reason of the tunnel reoptimization: - unknown: the reason is not known - periodicTimerExpiry: Periodic Reoptimization - bandwidthCLIChange: the tunnel bandwidth has been changed from CLI - bandwidthOverflow: an auto-bandwidth overflow occurred - bandwidthUnderflow: an auto-bandwidth underflow occured - bandwidthAdjustment: an auto-bandwidth application occured - fastReRoute: a fast re-route occured - cliRequest: User-triggerred - metricTypeChange: tunnel metric type has been changed from CLI - preferredPathExists: preferred-path-exists message received from a downstream node - poSwitchoverTrigger: User-requested path-option switchover - bandwidthChange: bandwidth change - autoBandwidth: Auto Bandwidth - remergeError: Remerge Error - dueToMaximumMetric: Reoptimization due to receiving an LSA with MAX metric - pathProtectionSwitchover: Path Protection Switchover - iEPEnableReoptimization: IEP Enable Reoptimization - affinityPathVerificationFail: Affinity path verification failure - softPreemption: soft preemption (see RFC 5712) - preferredTreeExists: preferred-tree-exists message received from a downstream node - costLimitPathVerificationFail: Cost Limit path verification failure - linkupReopt: link state up - iEPChangeReoptimization: inuse explicit-path change - poChangeReoptimization: inuse path-option change - bfdSessionTypeChange: a bfd session type change occured This object is intended to be included in the trap mplsTunnelReoptimized defined in MPLS-TE-STD-MIB.")


class _CmplsTunnelInsuffBWFailedOperation_Type(Integer32):
    """Custom type cmplsTunnelInsuffBWFailedOperation based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("failedToSetup", 2),
          ("failedToReoptimize", 3))
    )


_CmplsTunnelInsuffBWFailedOperation_Type.__name__ = "Integer32"
_CmplsTunnelInsuffBWFailedOperation_Object = MibTableColumn
cmplsTunnelInsuffBWFailedOperation = _CmplsTunnelInsuffBWFailedOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 2, 1, 2),
    _CmplsTunnelInsuffBWFailedOperation_Type()
)
cmplsTunnelInsuffBWFailedOperation.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmplsTunnelInsuffBWFailedOperation.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelInsuffBWFailedOperation.setDescription("This object indicates whether the tunnel could not be setup or reoptimized because of insufficient bandwidth: - unknown: the reason is not known - failedToSetup: insufficient bandwidth during initial setup - failedToReoptimize: insufficient bandwidth during reoptimization")


class _CmplsTunnelPreemptionType_Type(Integer32):
    """Custom type cmplsTunnelPreemptionType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("hardPreemption", 2),
          ("softPreemption", 3),
          ("frrSoftPreemption", 4))
    )


_CmplsTunnelPreemptionType_Type.__name__ = "Integer32"
_CmplsTunnelPreemptionType_Object = MibTableColumn
cmplsTunnelPreemptionType = _CmplsTunnelPreemptionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 2, 1, 3),
    _CmplsTunnelPreemptionType_Type()
)
cmplsTunnelPreemptionType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmplsTunnelPreemptionType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelPreemptionType.setDescription("This object indicates LSP Preemption type of this LSP: - unknown: the type is not known - hardPreemption: the preempted LSP resources are freed immediately; the LSP is broken immediately and the traffic is disrupted. - softPreemption: the resources release pending on the reoptimization of this LSP. The head of the LSP reroutes the traffic before the LSP is broken. - frrSoftPreemption: similar to softPreemption. In this case the traffic of the soft preempted LSP is switched to the backup. See: Farrel, A., Interim Report on MPLS Pre-emption, draft-farrel-mpls-preemption-interim-00.txt, work in progress")
_CmplsTunnelPreemptionLinkAddrType_Type = InetAddressType
_CmplsTunnelPreemptionLinkAddrType_Object = MibTableColumn
cmplsTunnelPreemptionLinkAddrType = _CmplsTunnelPreemptionLinkAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 2, 1, 4),
    _CmplsTunnelPreemptionLinkAddrType_Type()
)
cmplsTunnelPreemptionLinkAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmplsTunnelPreemptionLinkAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelPreemptionLinkAddrType.setDescription("This object indicates the address type of the link where the preemption occurs - another, higher priority LSP is being admitted on this link and there is not enough bandwidth for it causing this LSP to be preempted (removed) from this link: - unknown: the object cmplsTunnelPreemptionLinkAddr does not contain any address - ipv4: the object cmplsTunnelPreemptionLinkAddr contains the IPv4 address - ipv6: the object cmplsTunnelPreemptionLinkAddr contains the IPv6 address")
_CmplsTunnelPreemptionLinkAddr_Type = InetAddress
_CmplsTunnelPreemptionLinkAddr_Object = MibTableColumn
cmplsTunnelPreemptionLinkAddr = _CmplsTunnelPreemptionLinkAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 2, 1, 5),
    _CmplsTunnelPreemptionLinkAddr_Type()
)
cmplsTunnelPreemptionLinkAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmplsTunnelPreemptionLinkAddr.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelPreemptionLinkAddr.setDescription("This object indicates the address of the link where the preemption occurs - another, higher priority LSP is being admitted on this link and there is not enough bandwidth for it causing this LSP to be preempted (removed) from this link.")


class _CmplsTunnelReRoutePendingClearReason_Type(Integer32):
    """Custom type cmplsTunnelReRoutePendingClearReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("reoptimized", 2),
          ("reinstated", 3))
    )


_CmplsTunnelReRoutePendingClearReason_Type.__name__ = "Integer32"
_CmplsTunnelReRoutePendingClearReason_Object = MibTableColumn
cmplsTunnelReRoutePendingClearReason = _CmplsTunnelReRoutePendingClearReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 2, 1, 6),
    _CmplsTunnelReRoutePendingClearReason_Type()
)
cmplsTunnelReRoutePendingClearReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmplsTunnelReRoutePendingClearReason.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReRoutePendingClearReason.setDescription("This object indicates the reason why the tunnel is not longer in the reroute pending state: - unknown: the reason is unknown - reoptimized: the tunnel has been reoptimized - reinstated: the tunnel has been reinstated")
_CmplsTeTunnelFailReasonTable_Object = MibTable
cmplsTeTunnelFailReasonTable = _CmplsTeTunnelFailReasonTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 3)
)
if mibBuilder.loadTexts:
    cmplsTeTunnelFailReasonTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeTunnelFailReasonTable.setDescription("This table is used in order to indicate the causes for the MPLS TE tunnel failure notifications.")
_CmplsTeTunnelFailReasonEntry_Object = MibTableRow
cmplsTeTunnelFailReasonEntry = _CmplsTeTunnelFailReasonEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 3, 1)
)
cmplsTeTunnelFailReasonEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelARHopListIndex"),
)
if mibBuilder.loadTexts:
    cmplsTeTunnelFailReasonEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeTunnelFailReasonEntry.setDescription("A conceptual row in the cmplsTeTunnelFailReasonTable.")


class _CmplsTeFailReasonType_Type(Integer32):
    """Custom type cmplsTeFailReasonType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("bfd", 2),
          ("generalTe", 3))
    )


_CmplsTeFailReasonType_Type.__name__ = "Integer32"
_CmplsTeFailReasonType_Object = MibTableColumn
cmplsTeFailReasonType = _CmplsTeFailReasonType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 3, 1, 1),
    _CmplsTeFailReasonType_Type()
)
cmplsTeFailReasonType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeFailReasonType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeFailReasonType.setDescription("This object indicates the type (category) of fail reason.")
_CmplsTeFailReason_Type = Integer32
_CmplsTeFailReason_Object = MibTableColumn
cmplsTeFailReason = _CmplsTeFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 3, 1, 2),
    _CmplsTeFailReason_Type()
)
cmplsTeFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeFailReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmplsTeFailReason.setDescription("This object indicates specific fail reason value based on the fail reason type indicated by cmplsTeFailReasonType. Fail Reason Type Fail Reason Value Type ---------------- ----------------------- bfd(2) CiscoBfdDiag generalTe(3) CmplsTeTunnelDiag This object is replaced by cmplsTeFailReasonRev")


class _CmplsTeFailReasonRev_Type(Integer32):
    """Custom type cmplsTeFailReasonRev based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              21)
        )
    )
    namedValues = NamedValues(
        *(("noDiagnostic", 0),
          ("controlDetectionTimeExpired", 1),
          ("echoFunctionFailed", 2),
          ("neighborSignaledSessionDown", 3),
          ("forwardingPlaneReset", 4),
          ("pathDown", 5),
          ("concatenatedPathDown", 6),
          ("administrativelyDown", 7),
          ("reverseConcatenatedPathDown", 8),
          ("unknown", 9),
          ("bfdSessionBringupTimeout", 21))
    )


_CmplsTeFailReasonRev_Type.__name__ = "Integer32"
_CmplsTeFailReasonRev_Object = MibTableColumn
cmplsTeFailReasonRev = _CmplsTeFailReasonRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 3, 1, 3),
    _CmplsTeFailReasonRev_Type()
)
cmplsTeFailReasonRev.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmplsTeFailReasonRev.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeFailReasonRev.setDescription("This object provieds more deails on fail reason. cmplsTeFailReason values for reasonType bfd(2) mirror the CiscoBfdDiag values: - noDiagnostic No bfd diagnostic info - controlDetectionTimeExpired Control Detection Timer Expired - echoFunctionFailed Echo Function Failed - neighborSignaledSessionDown Neighbor Signaled Session Down - forwardingPlaneReset Forwarding Plane Reset - pathDown Path Down - concatenatedPathDown Concatenated Path Down - administrativelyDown Administratively Down - reverseConcatenatedPathDown Reverse Concatenated Path Down - unknown Unknown error code cmplsTeFailReason values for reasonType generalTe(3) mirror the CmplsTeTunnelDiag values: - unknown Unknown error code - bfdSessionBringupTimeout bfd session failed to come up before timeout")
_CmplsTunnelLoadshareTable_Object = MibTable
cmplsTunnelLoadshareTable = _CmplsTunnelLoadshareTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 4)
)
if mibBuilder.loadTexts:
    cmplsTunnelLoadshareTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelLoadshareTable.setDescription("This table is used in order to manage load data.")
_CmplsTunnelLoadshareEntry_Object = MibTableRow
cmplsTunnelLoadshareEntry = _CmplsTunnelLoadshareEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 4, 1)
)
cmplsTunnelLoadshareEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
)
if mibBuilder.loadTexts:
    cmplsTunnelLoadshareEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelLoadshareEntry.setDescription("A conceptual row in cmplsTunnelLoadshareTable. There is an entry in this table for each MPLS-TE tunnel.")


class _CmplsTunnelLoadShare_Type(Unsigned32):
    """Custom type cmplsTunnelLoadShare based on Unsigned32"""
    defaultValue = 0


_CmplsTunnelLoadShare_Type.__name__ = "Unsigned32"
_CmplsTunnelLoadShare_Object = MibTableColumn
cmplsTunnelLoadShare = _CmplsTunnelLoadShare_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 4, 1, 1),
    _CmplsTunnelLoadShare_Type()
)
cmplsTunnelLoadShare.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTunnelLoadShare.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelLoadShare.setDescription("This object indicates the Load-share as defined by the bandwidth attribute (default) or explicitly configured using the load-share command under tunnel configuration.")
_CmplsTeStdExtMIBObjectsGlobal_ObjectIdentity = ObjectIdentity
cmplsTeStdExtMIBObjectsGlobal = _CmplsTeStdExtMIBObjectsGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 5)
)


class _CmplsTeLoadshareBalance_Type(Integer32):
    """Custom type cmplsTeLoadshareBalance based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("equal", 0),
          ("unequal", 1))
    )


_CmplsTeLoadshareBalance_Type.__name__ = "Integer32"
_CmplsTeLoadshareBalance_Object = MibScalar
cmplsTeLoadshareBalance = _CmplsTeLoadshareBalance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 1, 5, 1),
    _CmplsTeLoadshareBalance_Type()
)
cmplsTeLoadshareBalance.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTeLoadshareBalance.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeLoadshareBalance.setDescription("This object indicates if the load-share balance is equal or unequal.")
_CmplsTeStdExtMIBConform_ObjectIdentity = ObjectIdentity
cmplsTeStdExtMIBConform = _CmplsTeStdExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2)
)
_CmplsTeStdExtMIBCompliances_ObjectIdentity = ObjectIdentity
cmplsTeStdExtMIBCompliances = _CmplsTeStdExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 1)
)
_CmplsTeStdExtMIBGroups_ObjectIdentity = ObjectIdentity
cmplsTeStdExtMIBGroups = _CmplsTeStdExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2)
)

# Managed Objects groups

cmplsTeStdExtMIBAutoBWObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 1)
)
cmplsTeStdExtMIBAutoBWObjectGroup.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWStatus"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWMin"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWMax"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWAdjThreshPercs"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWAdjThreshBW"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWApplicationFrequency"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWCollectionFrequency"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWLastAppliedBW"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWApplications"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWLastApplicationTrigger"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWOverflowApplications"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWOverflowOccurrences"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWUnderflowApplications"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWUnderflowOccurrences"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWUnderflowHighestBW"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWRequested"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWSignaled"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWCollectOnlyRequested"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWHighest"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWCollectedSamples"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWAppRejectReason"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBAutoBWObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBAutoBWObjectGroup.setDescription("This contains the main MPLS TE extensions groups.")

cmplsTeStdExtMIBAutoBWOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 2)
)
cmplsTeStdExtMIBAutoBWOptionalGroup.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWOverflowThreshPercs"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWOverflowThreshBW"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWOverflowLimit"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWUnderflowThreshPercs"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWUnderflowThreshBW"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWUnderflowLimit"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelAutoBWJitter"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBAutoBWOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBAutoBWOptionalGroup.setDescription("This contains the optional MPLS TE extensions groups.")

cmplsTeStdExtMIBTrapObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 3)
)
cmplsTeStdExtMIBTrapObjectsGroup.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelReoptReason"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelInsuffBWFailedOperation"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionType"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionLinkAddrType"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionLinkAddr"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBTrapObjectsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBTrapObjectsGroup.setDescription("This contains the MPLS TE extended traps objects. This object is replaced by cmplsTeStdExtMIBTrapObjectsGroupRev1")

cmplsTeStdExtMIBTrapObjectsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 4)
)
cmplsTeStdExtMIBTrapObjectsGroupRev1.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelReoptReason"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelInsuffBWFailedOperation"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionType"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionLinkAddrType"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionLinkAddr"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelReRoutePendingClearReason"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBTrapObjectsGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBTrapObjectsGroupRev1.setDescription("This contains the optional MPLS TE extensions groups.")

cmplsTeStdExtMIBFailTeTrapObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 7)
)
cmplsTeStdExtMIBFailTeTrapObjectsGroup.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeFailReasonType"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeFailReason"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBFailTeTrapObjectsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBFailTeTrapObjectsGroup.setDescription("This contains the MPLS TE extended traps objects related to BFD over TE LSP. This object is replaced by cmplsTeStdExtMIBFailTeTrapObjectsGroupRev1")

cmplsTeStdExtMIBLoadShareObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 8)
)
cmplsTeStdExtMIBLoadShareObjectsGroup.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelLoadShare"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeLoadshareBalance"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBLoadShareObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBLoadShareObjectsGroup.setDescription("This contains the MPLS TE extended objects related to TE loadshare.")

cmplsTeStdExtMIBFailTeTrapObjectsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 9)
)
cmplsTeStdExtMIBFailTeTrapObjectsGroupRev1.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeFailReasonType"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeFailReasonRev"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBFailTeTrapObjectsGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBFailTeTrapObjectsGroupRev1.setDescription("This contains the MPLS TE extended traps objects related to BFD over TE LSP.")


# Notification objects

cmplsTunnelPreempt = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 0, 1)
)
cmplsTunnelPreempt.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelName"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionType"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionLinkAddrType"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreemptionLinkAddr"))
)
if mibBuilder.loadTexts:
    cmplsTunnelPreempt.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTunnelPreempt.setDescription("This notification is generated when a MPLS TE tunnel is preempted.")

cmplsTunnelInsuffBW = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 0, 2)
)
cmplsTunnelInsuffBW.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelName"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelInsuffBWFailedOperation"))
)
if mibBuilder.loadTexts:
    cmplsTunnelInsuffBW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTunnelInsuffBW.setDescription("This notification is generated when a MPLS TE tunnel could not be setup or reoptimized.")

cmplsTunnelReRoutePending = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 0, 3)
)
cmplsTunnelReRoutePending.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelName"))
)
if mibBuilder.loadTexts:
    cmplsTunnelReRoutePending.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTunnelReRoutePending.setDescription("This notification is generated when re-route is required for the tunnel.")

cmplsTunnelReRoutePendingClear = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 0, 4)
)
cmplsTunnelReRoutePendingClear.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelName"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelReRoutePendingClearReason"))
)
if mibBuilder.loadTexts:
    cmplsTunnelReRoutePendingClear.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTunnelReRoutePendingClear.setDescription("This notification is generated when tunnel no longer needs to be re-routed.")

cmplsTunnelBringupFail = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 0, 5)
)
cmplsTunnelBringupFail.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelName"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeFailReasonType"))
)
if mibBuilder.loadTexts:
    cmplsTunnelBringupFail.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTunnelBringupFail.setDescription("This notification is generated when MPLS TE tunnel failed to come up")


# Notifications groups

cmplsTeStdExtMIBTrapGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 5)
)
cmplsTeStdExtMIBTrapGroup.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelPreempt"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelInsuffBW"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelReRoutePending"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelReRoutePendingClear"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBTrapGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBTrapGroup.setDescription("This contains the MPLS TE extended traps.")

cmplsTeStdExtMIBFailTeTrapGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 2, 6)
)
cmplsTeStdExtMIBFailTeTrapGroup.setObjects(
    ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTunnelBringupFail")
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBFailTeTrapGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBFailTeTrapGroup.setDescription("This contains the MPLS TE extended traps related to BFD over TE LSP.")


# Agent capabilities


# Module compliance

cmplsTeStdExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 1, 1)
)
cmplsTeStdExtMIBCompliance.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWOptionalGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWObjectGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBCompliance.setDescription("This is the main compliance statement for the MIB.")

cmplsTeStdExtMIBCompliancesRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 1, 2)
)
cmplsTeStdExtMIBCompliancesRev1.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWOptionalGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWObjectGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBTrapGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBTrapObjectsGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBCompliancesRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBCompliancesRev1.setDescription("This is the main compliance statement for the MIB. Adding the extended traps.")

cmplsTeStdExtMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 1, 3)
)
cmplsTeStdExtMIBComplianceRev2.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWOptionalGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWObjectGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBTrapGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBTrapObjectsGroupRev1"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBComplianceRev2.setDescription("This is the main compliance statement for the MIB")

cmplsTeStdExtMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 1, 4)
)
cmplsTeStdExtMIBComplianceRev3.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWOptionalGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWObjectGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBTrapGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBTrapObjectsGroupRev1"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBFailTeTrapGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBFailTeTrapObjectsGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBComplianceRev3.setDescription("This is the main compliance statement for the MIB")

cmplsTeStdExtMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 738, 2, 1, 5)
)
cmplsTeStdExtMIBComplianceRev4.setObjects(
      *(("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWOptionalGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBAutoBWObjectGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBTrapGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBTrapObjectsGroupRev1"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBFailTeTrapGroup"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBFailTeTrapObjectsGroupRev1"),
        ("CISCO-MPLS-TE-STD-EXT-MIB", "cmplsTeStdExtMIBLoadShareObjectsGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeStdExtMIBComplianceRev4.setDescription("This is the main compliance statement for the MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MPLS-TE-STD-EXT-MIB",
    **{"CmplsTeTunnelDiag": CmplsTeTunnelDiag,
       "CmplsTunnelBWPercent": CmplsTunnelBWPercent,
       "cmplsTeStdExtMIB": cmplsTeStdExtMIB,
       "cmplsTeStdExtMIBNotifs": cmplsTeStdExtMIBNotifs,
       "cmplsTunnelPreempt": cmplsTunnelPreempt,
       "cmplsTunnelInsuffBW": cmplsTunnelInsuffBW,
       "cmplsTunnelReRoutePending": cmplsTunnelReRoutePending,
       "cmplsTunnelReRoutePendingClear": cmplsTunnelReRoutePendingClear,
       "cmplsTunnelBringupFail": cmplsTunnelBringupFail,
       "cmplsTeStdExtMIBObjects": cmplsTeStdExtMIBObjects,
       "cmplsTunnelAutoBWTable": cmplsTunnelAutoBWTable,
       "cmplsTunnelAutoBWEntry": cmplsTunnelAutoBWEntry,
       "cmplsTunnelAutoBWStatus": cmplsTunnelAutoBWStatus,
       "cmplsTunnelAutoBWMin": cmplsTunnelAutoBWMin,
       "cmplsTunnelAutoBWMax": cmplsTunnelAutoBWMax,
       "cmplsTunnelAutoBWAdjThreshPercs": cmplsTunnelAutoBWAdjThreshPercs,
       "cmplsTunnelAutoBWAdjThreshBW": cmplsTunnelAutoBWAdjThreshBW,
       "cmplsTunnelAutoBWOverflowThreshPercs": cmplsTunnelAutoBWOverflowThreshPercs,
       "cmplsTunnelAutoBWOverflowThreshBW": cmplsTunnelAutoBWOverflowThreshBW,
       "cmplsTunnelAutoBWOverflowLimit": cmplsTunnelAutoBWOverflowLimit,
       "cmplsTunnelAutoBWUnderflowThreshPercs": cmplsTunnelAutoBWUnderflowThreshPercs,
       "cmplsTunnelAutoBWUnderflowThreshBW": cmplsTunnelAutoBWUnderflowThreshBW,
       "cmplsTunnelAutoBWUnderflowLimit": cmplsTunnelAutoBWUnderflowLimit,
       "cmplsTunnelAutoBWApplicationFrequency": cmplsTunnelAutoBWApplicationFrequency,
       "cmplsTunnelAutoBWCollectionFrequency": cmplsTunnelAutoBWCollectionFrequency,
       "cmplsTunnelAutoBWLastAppliedBW": cmplsTunnelAutoBWLastAppliedBW,
       "cmplsTunnelAutoBWApplications": cmplsTunnelAutoBWApplications,
       "cmplsTunnelAutoBWLastApplicationTrigger": cmplsTunnelAutoBWLastApplicationTrigger,
       "cmplsTunnelAutoBWOverflowApplications": cmplsTunnelAutoBWOverflowApplications,
       "cmplsTunnelAutoBWOverflowOccurrences": cmplsTunnelAutoBWOverflowOccurrences,
       "cmplsTunnelAutoBWUnderflowApplications": cmplsTunnelAutoBWUnderflowApplications,
       "cmplsTunnelAutoBWUnderflowOccurrences": cmplsTunnelAutoBWUnderflowOccurrences,
       "cmplsTunnelAutoBWUnderflowHighestBW": cmplsTunnelAutoBWUnderflowHighestBW,
       "cmplsTunnelAutoBWRequested": cmplsTunnelAutoBWRequested,
       "cmplsTunnelAutoBWSignaled": cmplsTunnelAutoBWSignaled,
       "cmplsTunnelAutoBWCollectOnlyRequested": cmplsTunnelAutoBWCollectOnlyRequested,
       "cmplsTunnelAutoBWHighest": cmplsTunnelAutoBWHighest,
       "cmplsTunnelAutoBWCollectedSamples": cmplsTunnelAutoBWCollectedSamples,
       "cmplsTunnelAutoBWJitter": cmplsTunnelAutoBWJitter,
       "cmplsTunnelAutoBWAppRejectReason": cmplsTunnelAutoBWAppRejectReason,
       "cmplsTeTunnelReasonTable": cmplsTeTunnelReasonTable,
       "cmplsTeTunnelReasonEntry": cmplsTeTunnelReasonEntry,
       "cmplsTunnelReoptReason": cmplsTunnelReoptReason,
       "cmplsTunnelInsuffBWFailedOperation": cmplsTunnelInsuffBWFailedOperation,
       "cmplsTunnelPreemptionType": cmplsTunnelPreemptionType,
       "cmplsTunnelPreemptionLinkAddrType": cmplsTunnelPreemptionLinkAddrType,
       "cmplsTunnelPreemptionLinkAddr": cmplsTunnelPreemptionLinkAddr,
       "cmplsTunnelReRoutePendingClearReason": cmplsTunnelReRoutePendingClearReason,
       "cmplsTeTunnelFailReasonTable": cmplsTeTunnelFailReasonTable,
       "cmplsTeTunnelFailReasonEntry": cmplsTeTunnelFailReasonEntry,
       "cmplsTeFailReasonType": cmplsTeFailReasonType,
       "cmplsTeFailReason": cmplsTeFailReason,
       "cmplsTeFailReasonRev": cmplsTeFailReasonRev,
       "cmplsTunnelLoadshareTable": cmplsTunnelLoadshareTable,
       "cmplsTunnelLoadshareEntry": cmplsTunnelLoadshareEntry,
       "cmplsTunnelLoadShare": cmplsTunnelLoadShare,
       "cmplsTeStdExtMIBObjectsGlobal": cmplsTeStdExtMIBObjectsGlobal,
       "cmplsTeLoadshareBalance": cmplsTeLoadshareBalance,
       "cmplsTeStdExtMIBConform": cmplsTeStdExtMIBConform,
       "cmplsTeStdExtMIBCompliances": cmplsTeStdExtMIBCompliances,
       "cmplsTeStdExtMIBCompliance": cmplsTeStdExtMIBCompliance,
       "cmplsTeStdExtMIBCompliancesRev1": cmplsTeStdExtMIBCompliancesRev1,
       "cmplsTeStdExtMIBComplianceRev2": cmplsTeStdExtMIBComplianceRev2,
       "cmplsTeStdExtMIBComplianceRev3": cmplsTeStdExtMIBComplianceRev3,
       "cmplsTeStdExtMIBComplianceRev4": cmplsTeStdExtMIBComplianceRev4,
       "cmplsTeStdExtMIBGroups": cmplsTeStdExtMIBGroups,
       "cmplsTeStdExtMIBAutoBWObjectGroup": cmplsTeStdExtMIBAutoBWObjectGroup,
       "cmplsTeStdExtMIBAutoBWOptionalGroup": cmplsTeStdExtMIBAutoBWOptionalGroup,
       "cmplsTeStdExtMIBTrapObjectsGroup": cmplsTeStdExtMIBTrapObjectsGroup,
       "cmplsTeStdExtMIBTrapObjectsGroupRev1": cmplsTeStdExtMIBTrapObjectsGroupRev1,
       "cmplsTeStdExtMIBTrapGroup": cmplsTeStdExtMIBTrapGroup,
       "cmplsTeStdExtMIBFailTeTrapGroup": cmplsTeStdExtMIBFailTeTrapGroup,
       "cmplsTeStdExtMIBFailTeTrapObjectsGroup": cmplsTeStdExtMIBFailTeTrapObjectsGroup,
       "cmplsTeStdExtMIBLoadShareObjectsGroup": cmplsTeStdExtMIBLoadShareObjectsGroup,
       "cmplsTeStdExtMIBFailTeTrapObjectsGroupRev1": cmplsTeStdExtMIBFailTeTrapObjectsGroupRev1}
)
