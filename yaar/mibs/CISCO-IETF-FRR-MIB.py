# SNMP MIB module (CISCO-IETF-FRR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-FRR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:21 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

(MplsBitRate,
 MplsLsrIdentifier,
 MplsTunnelAffinity,
 MplsTunnelIndex,
 MplsTunnelInstanceIndex) = mibBuilder.importSymbols(
    "MPLS-TC-STD-MIB",
    "MplsBitRate",
    "MplsLsrIdentifier",
    "MplsTunnelAffinity",
    "MplsTunnelIndex",
    "MplsTunnelInstanceIndex")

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
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cmplsFrrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98)
)
if mibBuilder.loadTexts:
    cmplsFrrMIB.setRevisions(
        ("2008-04-29 12:00",
         "2002-11-05 12:00",
         "2002-11-01 12:00",
         "2002-03-22 12:00")
    )
if mibBuilder.loadTexts:
    cmplsFrrMIB.setLastUpdated("200804291200Z")
if mibBuilder.loadTexts:
    cmplsFrrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cmplsFrrMIB.setContactInfo(" Adrien Grise Postal: 300 Apollo Drive Cisco Systems, Inc. Chelmsford, MA 01824 Tel: +1-978-497-3989 Email: agrise@cisco.com Thomas D. Nadeau Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01924 Tel: +1-978-244-3051 Email: tnadeau@cisco.com MPLS MIB Development Team Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01924 Tel: +1-978-497-3989 Email: ch-mpls-mib-dev@cisco.com ")
if mibBuilder.loadTexts:
    cmplsFrrMIB.setDescription("This MIB module contains managed object definitions for MPLS Fast Reroute (FRR) as defined in:Pan, P., Gan, D., Swallow, G., Vasseur, J.Ph., Cooper, D., Atlas, A., Jork, M., Fast Reroute Techniques in RSVP-TE, draft-ietf-mpls-rsvp-lsp-fastreroute- 00.txt, January 2002.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MplsFrrDetourIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "Index into mplsFrrDetourTable."


# MIB Managed Objects in the order of their OIDs

_CmplsFrrNotif_ObjectIdentity = ObjectIdentity
cmplsFrrNotif = _CmplsFrrNotif_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 0)
)
_CmplsFrrScalars_ObjectIdentity = ObjectIdentity
cmplsFrrScalars = _CmplsFrrScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1)
)


class _CmplsFrrDetourIncoming_Type(Unsigned32):
    """Custom type cmplsFrrDetourIncoming based on Unsigned32"""
    defaultValue = 0


_CmplsFrrDetourIncoming_Type.__name__ = "Unsigned32"
_CmplsFrrDetourIncoming_Object = MibScalar
cmplsFrrDetourIncoming = _CmplsFrrDetourIncoming_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 1),
    _CmplsFrrDetourIncoming_Type()
)
cmplsFrrDetourIncoming.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrDetourIncoming.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrDetourIncoming.setDescription("The number of detour LSPs entering the device if mplsFrrConstProtectionMethod is set to oneToOneBackup(0), or or 0 if mplsFrrConstProtectionMethod is set to facilityBackup(1).")


class _CmplsFrrDetourOutgoing_Type(Unsigned32):
    """Custom type cmplsFrrDetourOutgoing based on Unsigned32"""
    defaultValue = 0


_CmplsFrrDetourOutgoing_Type.__name__ = "Unsigned32"
_CmplsFrrDetourOutgoing_Object = MibScalar
cmplsFrrDetourOutgoing = _CmplsFrrDetourOutgoing_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 2),
    _CmplsFrrDetourOutgoing_Type()
)
cmplsFrrDetourOutgoing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrDetourOutgoing.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrDetourOutgoing.setDescription("The number of detour LSPs leaving the device if mplsFrrConstProtectionMethod is set to oneToOneBackup(0), or 0 if mplsFrrConstProtectionMethod is set to to facilityBackup(1).")


class _CmplsFrrDetourOriginating_Type(Unsigned32):
    """Custom type cmplsFrrDetourOriginating based on Unsigned32"""
    defaultValue = 0


_CmplsFrrDetourOriginating_Type.__name__ = "Unsigned32"
_CmplsFrrDetourOriginating_Object = MibScalar
cmplsFrrDetourOriginating = _CmplsFrrDetourOriginating_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 3),
    _CmplsFrrDetourOriginating_Type()
)
cmplsFrrDetourOriginating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrDetourOriginating.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrDetourOriginating.setDescription("The number of detour LSPs originating at this PLR if mplsFrrConstProtectionMethod is set to oneToOneBackup(0). This object MUST return 0 if the mplsFrrConstProtectionMethod is set to facilityBackup(1).")


class _CmplsFrrSwitchover_Type(Unsigned32):
    """Custom type cmplsFrrSwitchover based on Unsigned32"""
    defaultValue = 0


_CmplsFrrSwitchover_Type.__name__ = "Unsigned32"
_CmplsFrrSwitchover_Object = MibScalar
cmplsFrrSwitchover = _CmplsFrrSwitchover_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 4),
    _CmplsFrrSwitchover_Type()
)
cmplsFrrSwitchover.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrSwitchover.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrSwitchover.setDescription("The number of tunnel instances that are switched over to their corresponding detour LSP if mplsFrrConstProtectionMethod is set to oneToOneBackup(0), or tunnels being switched over if mplsFrrConstProtectionMethod is set to facilityBackup(1).")


class _CmplsFrrNumOfConfIfs_Type(Unsigned32):
    """Custom type cmplsFrrNumOfConfIfs based on Unsigned32"""
    defaultValue = 0


_CmplsFrrNumOfConfIfs_Type.__name__ = "Unsigned32"
_CmplsFrrNumOfConfIfs_Object = MibScalar
cmplsFrrNumOfConfIfs = _CmplsFrrNumOfConfIfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 5),
    _CmplsFrrNumOfConfIfs_Type()
)
cmplsFrrNumOfConfIfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrNumOfConfIfs.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrNumOfConfIfs.setDescription("Indicates the number of MPLS interfaces configured for protection by the FRR feature, otherwise this value MUST return 0 to indicate that LSPs traversing any interface may be protected.")


class _CmplsFrrActProtectedIfs_Type(Unsigned32):
    """Custom type cmplsFrrActProtectedIfs based on Unsigned32"""
    defaultValue = 0


_CmplsFrrActProtectedIfs_Type.__name__ = "Unsigned32"
_CmplsFrrActProtectedIfs_Object = MibScalar
cmplsFrrActProtectedIfs = _CmplsFrrActProtectedIfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 6),
    _CmplsFrrActProtectedIfs_Type()
)
cmplsFrrActProtectedIfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrActProtectedIfs.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrActProtectedIfs.setDescription("Indicates the number of interfaces currently being protected by the FRR feature if mplsFrrConstProtectionMethod is set to facilityBackup(1), otherwise this value should return 0 to indicate that LSPs traversing any interface may be protected. This value MUST be less than or equal to mplsFrrConfIfs.")


class _CmplsFrrConfProtectingTuns_Type(Unsigned32):
    """Custom type cmplsFrrConfProtectingTuns based on Unsigned32"""
    defaultValue = 0


_CmplsFrrConfProtectingTuns_Type.__name__ = "Unsigned32"
_CmplsFrrConfProtectingTuns_Object = MibScalar
cmplsFrrConfProtectingTuns = _CmplsFrrConfProtectingTuns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 7),
    _CmplsFrrConfProtectingTuns_Type()
)
cmplsFrrConfProtectingTuns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrConfProtectingTuns.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConfProtectingTuns.setDescription("Indicates the number of bypass tunnels configured to protect facilities on this LSR using the FRR feature if mplsFrrConstProtectionMethod is set to facilityBackup(1), otherwise this value MUST return 0.")


class _CmplsFrrActProtectedTuns_Type(Unsigned32):
    """Custom type cmplsFrrActProtectedTuns based on Unsigned32"""
    defaultValue = 0


_CmplsFrrActProtectedTuns_Type.__name__ = "Unsigned32"
_CmplsFrrActProtectedTuns_Object = MibScalar
cmplsFrrActProtectedTuns = _CmplsFrrActProtectedTuns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 8),
    _CmplsFrrActProtectedTuns_Type()
)
cmplsFrrActProtectedTuns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrActProtectedTuns.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrActProtectedTuns.setDescription("Indicates the number of bypass tunnels indicated in mplsFrrConfProtectingTuns whose operStatus is up(1) indicating that they are currently protecting facilities on this LSR using the FRR feature. This object MUST return 0 if mplsFrrConstProtectionMethod is set to facilityBackup(1).")


class _CmplsFrrActProtectedLSPs_Type(Unsigned32):
    """Custom type cmplsFrrActProtectedLSPs based on Unsigned32"""
    defaultValue = 0


_CmplsFrrActProtectedLSPs_Type.__name__ = "Unsigned32"
_CmplsFrrActProtectedLSPs_Object = MibScalar
cmplsFrrActProtectedLSPs = _CmplsFrrActProtectedLSPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 9),
    _CmplsFrrActProtectedLSPs_Type()
)
cmplsFrrActProtectedLSPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrActProtectedLSPs.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrActProtectedLSPs.setDescription("Indicates the number of LSPs currently protected by the FRR feature. If mplsFrrConstProtectionMethod is set to facilityBackup(1)this object MUST return 0.")


class _CmplsFrrConstProtectionMethod_Type(Integer32):
    """Custom type cmplsFrrConstProtectionMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("oneToOneBackup", 0),
          ("facilityBackup", 1))
    )


_CmplsFrrConstProtectionMethod_Type.__name__ = "Integer32"
_CmplsFrrConstProtectionMethod_Object = MibScalar
cmplsFrrConstProtectionMethod = _CmplsFrrConstProtectionMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 10),
    _CmplsFrrConstProtectionMethod_Type()
)
cmplsFrrConstProtectionMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsFrrConstProtectionMethod.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstProtectionMethod.setDescription("Indicates which protection method is to be used for fast reroute. Some devices may require a reboot of their routing processors if this variable is changed. An agent which does not wish to reboot or modify its FRR mode MUST return an inconsistentValue error. Please consult the device's agent capability statement for more details.")


class _CmplsFrrNotifsEnabled_Type(TruthValue):
    """Custom type cmplsFrrNotifsEnabled based on TruthValue"""
    defaultValue = 2


_CmplsFrrNotifsEnabled_Type.__name__ = "TruthValue"
_CmplsFrrNotifsEnabled_Object = MibScalar
cmplsFrrNotifsEnabled = _CmplsFrrNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 11),
    _CmplsFrrNotifsEnabled_Type()
)
cmplsFrrNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsFrrNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrNotifsEnabled.setDescription("Enables or disables FRR notifications defined in this MIB module. Notifications are disabled by default.")


class _CmplsFrrLogTableMaxEntries_Type(Unsigned32):
    """Custom type cmplsFrrLogTableMaxEntries based on Unsigned32"""
    defaultValue = 0


_CmplsFrrLogTableMaxEntries_Type.__name__ = "Unsigned32"
_CmplsFrrLogTableMaxEntries_Object = MibScalar
cmplsFrrLogTableMaxEntries = _CmplsFrrLogTableMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 12),
    _CmplsFrrLogTableMaxEntries_Type()
)
cmplsFrrLogTableMaxEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsFrrLogTableMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogTableMaxEntries.setDescription("Indicates the maximum number of entries allowed in the FRR Log table. Agents receiving SETs for values that cannot be used must return an inconsistent value error. If a manager sets this value to 0, this indicates that no logging should take place by the agent. If this value is returned as 0, this indicates that no additional log entries will be added to the current table either because the table has been completely filled or logging has been disabled. However, agents may wish to not delete existing entries in the log table so that managers may review them in the future. It is implied that when mplsFrrLogTableCurrEntries has reached the value of this variable, that logging entries may not continue to be added to the table, although existing ones may remain. Furthermore, an agent may begin to delete existing (perhaps the oldest entries) entries to make room for new ones.")
_CmplsFrrLogTableCurrEntries_Type = Counter32
_CmplsFrrLogTableCurrEntries_Object = MibScalar
cmplsFrrLogTableCurrEntries = _CmplsFrrLogTableCurrEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 13),
    _CmplsFrrLogTableCurrEntries_Type()
)
cmplsFrrLogTableCurrEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrLogTableCurrEntries.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogTableCurrEntries.setDescription("Indicates the current number of entries in the FRR log table.")


class _CmplsFrrNotifMaxRate_Type(Unsigned32):
    """Custom type cmplsFrrNotifMaxRate based on Unsigned32"""
    defaultValue = 0


_CmplsFrrNotifMaxRate_Type.__name__ = "Unsigned32"
_CmplsFrrNotifMaxRate_Object = MibScalar
cmplsFrrNotifMaxRate = _CmplsFrrNotifMaxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 1, 14),
    _CmplsFrrNotifMaxRate_Type()
)
cmplsFrrNotifMaxRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsFrrNotifMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrNotifMaxRate.setDescription("This variable indicates the number of milliseconds that must elapse between notification emissions. If events occur more rapidly, the implementation may simply fail to emit these notifications during that period, or may queue them until an appropriate time in the future. A value of 0 means no minimum elapsed period is specified.")
_CmplsFrrObjects_ObjectIdentity = ObjectIdentity
cmplsFrrObjects = _CmplsFrrObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2)
)
_CmplsFrrGeneralObjects_ObjectIdentity = ObjectIdentity
cmplsFrrGeneralObjects = _CmplsFrrGeneralObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1)
)
_CmplsFrrConstTable_Object = MibTable
cmplsFrrConstTable = _CmplsFrrConstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cmplsFrrConstTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstTable.setDescription("This table shows detour setup constraints.")
_CmplsFrrConstEntry_Object = MibTableRow
cmplsFrrConstEntry = _CmplsFrrConstEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1)
)
cmplsFrrConstEntry.setIndexNames(
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrConstIfIndex"),
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrConstTunnelIndex"),
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrConstTunnelInstance"),
)
if mibBuilder.loadTexts:
    cmplsFrrConstEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstEntry.setDescription("An entry in this table represents detour LSP or bypass tunnel setup constraints for a tunnel instance to be protected by detour LSPs or a tunnel. Agents must allow entries in this table to be created only for tunnel instances that require fast-reroute. Entries indexed with mplsFrrConstIfIndex set to 0 apply to all interfaces on this device for which the FRR feature can operate on.")
_CmplsFrrConstIfIndex_Type = InterfaceIndexOrZero
_CmplsFrrConstIfIndex_Object = MibTableColumn
cmplsFrrConstIfIndex = _CmplsFrrConstIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 1),
    _CmplsFrrConstIfIndex_Type()
)
cmplsFrrConstIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrConstIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstIfIndex.setDescription("Uniquely identifies an interface for which fast reroute is configured. Tabular entries indexed with a 0 value apply to all interfaces on this device for which the FRR feature can operate on.")
_CmplsFrrConstTunnelIndex_Type = MplsTunnelIndex
_CmplsFrrConstTunnelIndex_Object = MibTableColumn
cmplsFrrConstTunnelIndex = _CmplsFrrConstTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 2),
    _CmplsFrrConstTunnelIndex_Type()
)
cmplsFrrConstTunnelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrConstTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstTunnelIndex.setDescription("Uniquely identifies a tunnel for which fast reroute is requested.")
_CmplsFrrConstTunnelInstance_Type = MplsTunnelInstanceIndex
_CmplsFrrConstTunnelInstance_Object = MibTableColumn
cmplsFrrConstTunnelInstance = _CmplsFrrConstTunnelInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 3),
    _CmplsFrrConstTunnelInstance_Type()
)
cmplsFrrConstTunnelInstance.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrConstTunnelInstance.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstTunnelInstance.setDescription("Uniquely identifies an instance of this tunnel for which fast reroute is requested.")


class _CmplsFrrConstSetupPrio_Type(Unsigned32):
    """Custom type cmplsFrrConstSetupPrio based on Unsigned32"""
    defaultValue = 7

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CmplsFrrConstSetupPrio_Type.__name__ = "Unsigned32"
_CmplsFrrConstSetupPrio_Object = MibTableColumn
cmplsFrrConstSetupPrio = _CmplsFrrConstSetupPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 4),
    _CmplsFrrConstSetupPrio_Type()
)
cmplsFrrConstSetupPrio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrConstSetupPrio.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstSetupPrio.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001")
if mibBuilder.loadTexts:
    cmplsFrrConstSetupPrio.setDescription("Indicates the setup priority of detour LSP.")


class _CmplsFrrConstHoldingPrio_Type(Unsigned32):
    """Custom type cmplsFrrConstHoldingPrio based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CmplsFrrConstHoldingPrio_Type.__name__ = "Unsigned32"
_CmplsFrrConstHoldingPrio_Object = MibTableColumn
cmplsFrrConstHoldingPrio = _CmplsFrrConstHoldingPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 5),
    _CmplsFrrConstHoldingPrio_Type()
)
cmplsFrrConstHoldingPrio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrConstHoldingPrio.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstHoldingPrio.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001")
if mibBuilder.loadTexts:
    cmplsFrrConstHoldingPrio.setDescription("Indicates the holding priority for detour LSP.")


class _CmplsFrrConstInclAnyAffinity_Type(MplsTunnelAffinity):
    """Custom type cmplsFrrConstInclAnyAffinity based on MplsTunnelAffinity"""
    defaultValue = 0


_CmplsFrrConstInclAnyAffinity_Type.__name__ = "MplsTunnelAffinity"
_CmplsFrrConstInclAnyAffinity_Object = MibTableColumn
cmplsFrrConstInclAnyAffinity = _CmplsFrrConstInclAnyAffinity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 6),
    _CmplsFrrConstInclAnyAffinity_Type()
)
cmplsFrrConstInclAnyAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrConstInclAnyAffinity.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstInclAnyAffinity.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001.")
if mibBuilder.loadTexts:
    cmplsFrrConstInclAnyAffinity.setDescription("A link satisfies the include-any constraint if and only if the constraint is zero, or the link and the constraint have a resource class in common.")


class _CmplsFrrConstInclAllAffinity_Type(MplsTunnelAffinity):
    """Custom type cmplsFrrConstInclAllAffinity based on MplsTunnelAffinity"""
    defaultValue = 0


_CmplsFrrConstInclAllAffinity_Type.__name__ = "MplsTunnelAffinity"
_CmplsFrrConstInclAllAffinity_Object = MibTableColumn
cmplsFrrConstInclAllAffinity = _CmplsFrrConstInclAllAffinity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 7),
    _CmplsFrrConstInclAllAffinity_Type()
)
cmplsFrrConstInclAllAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrConstInclAllAffinity.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstInclAllAffinity.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001.")
if mibBuilder.loadTexts:
    cmplsFrrConstInclAllAffinity.setDescription("A link satisfies the include-all constraint if and only if the link contains all of the administrative groups specified in the constraint.")


class _CmplsFrrConstExclAllAffinity_Type(MplsTunnelAffinity):
    """Custom type cmplsFrrConstExclAllAffinity based on MplsTunnelAffinity"""
    defaultValue = 0


_CmplsFrrConstExclAllAffinity_Type.__name__ = "MplsTunnelAffinity"
_CmplsFrrConstExclAllAffinity_Object = MibTableColumn
cmplsFrrConstExclAllAffinity = _CmplsFrrConstExclAllAffinity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 8),
    _CmplsFrrConstExclAllAffinity_Type()
)
cmplsFrrConstExclAllAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrConstExclAllAffinity.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstExclAllAffinity.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001.")
if mibBuilder.loadTexts:
    cmplsFrrConstExclAllAffinity.setDescription("A link satisfies the exclude-all constraint if and only if the link contains none of the administrative groups specified in the constraint.")


class _CmplsFrrConstHopLimit_Type(Unsigned32):
    """Custom type cmplsFrrConstHopLimit based on Unsigned32"""
    defaultValue = 32

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CmplsFrrConstHopLimit_Type.__name__ = "Unsigned32"
_CmplsFrrConstHopLimit_Object = MibTableColumn
cmplsFrrConstHopLimit = _CmplsFrrConstHopLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 9),
    _CmplsFrrConstHopLimit_Type()
)
cmplsFrrConstHopLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrConstHopLimit.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstHopLimit.setReference("Pan, P., Gan, D., Swallow, G., Vasseur, J.Ph., Cooper, D., Atlas, A., Jork, M., Fast Reroute Techniques in RSVP-TE, draft- ietf-mpls-rsvp-lsp-fastreroute-00.txt, January 2002. Work in progress.")
if mibBuilder.loadTexts:
    cmplsFrrConstHopLimit.setDescription("The maximum number of hops that the detour LSP may traverse.")


class _CmplsFrrConstBandwidth_Type(MplsBitRate):
    """Custom type cmplsFrrConstBandwidth based on MplsBitRate"""
    defaultValue = 1


_CmplsFrrConstBandwidth_Type.__name__ = "MplsBitRate"
_CmplsFrrConstBandwidth_Object = MibTableColumn
cmplsFrrConstBandwidth = _CmplsFrrConstBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 10),
    _CmplsFrrConstBandwidth_Type()
)
cmplsFrrConstBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrConstBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstBandwidth.setDescription("This variable represents the bandwidth for detour LSPs of this tunnel, in units of thousands of bits per second (Kbps).")
_CmplsFrrConstRowStatus_Type = RowStatus
_CmplsFrrConstRowStatus_Object = MibTableColumn
cmplsFrrConstRowStatus = _CmplsFrrConstRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 11),
    _CmplsFrrConstRowStatus_Type()
)
cmplsFrrConstRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrConstRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstRowStatus.setDescription("This object is used to create, modify, and/or delete a row in this table.")
_CmplsFrrConstNumProtectingTunOnIf_Type = Gauge32
_CmplsFrrConstNumProtectingTunOnIf_Object = MibTableColumn
cmplsFrrConstNumProtectingTunOnIf = _CmplsFrrConstNumProtectingTunOnIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 12),
    _CmplsFrrConstNumProtectingTunOnIf_Type()
)
cmplsFrrConstNumProtectingTunOnIf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrConstNumProtectingTunOnIf.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstNumProtectingTunOnIf.setDescription("The number of backup tunnels protecting the specified interface.")
_CmplsFrrConstNumProtectedTunOnIf_Type = Gauge32
_CmplsFrrConstNumProtectedTunOnIf_Object = MibTableColumn
cmplsFrrConstNumProtectedTunOnIf = _CmplsFrrConstNumProtectedTunOnIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 1, 1, 13),
    _CmplsFrrConstNumProtectedTunOnIf_Type()
)
cmplsFrrConstNumProtectedTunOnIf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrConstNumProtectedTunOnIf.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstNumProtectedTunOnIf.setDescription("The number of tunnels protected on this interface.")
_CmplsFrrLogTable_Object = MibTable
cmplsFrrLogTable = _CmplsFrrLogTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 2)
)
if mibBuilder.loadTexts:
    cmplsFrrLogTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogTable.setDescription("The fast reroute log table records fast reroute events such as protected links going up or down or the FRR feature kicking in.")
_CmplsFrrLogEntry_Object = MibTableRow
cmplsFrrLogEntry = _CmplsFrrLogEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 2, 1)
)
cmplsFrrLogEntry.setIndexNames(
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrLogIndex"),
)
if mibBuilder.loadTexts:
    cmplsFrrLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogEntry.setDescription("An entry in this table is created to describe one fast reroute event. Entries in this table are only created and destroyed by the agent implementation. The maximum number of entries in this log is governed by the scalar.")
_CmplsFrrLogIndex_Type = Unsigned32
_CmplsFrrLogIndex_Object = MibTableColumn
cmplsFrrLogIndex = _CmplsFrrLogIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 2, 1, 1),
    _CmplsFrrLogIndex_Type()
)
cmplsFrrLogIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrLogIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogIndex.setDescription("Uniquely identifies a fast reroute event entry.")
_CmplsFrrLogEventTime_Type = TimeStamp
_CmplsFrrLogEventTime_Object = MibTableColumn
cmplsFrrLogEventTime = _CmplsFrrLogEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 2, 1, 2),
    _CmplsFrrLogEventTime_Type()
)
cmplsFrrLogEventTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrLogEventTime.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogEventTime.setDescription("This object provides the amount of time ticks since this event occured.")
_CmplsFrrLogInterface_Type = InterfaceIndexOrZero
_CmplsFrrLogInterface_Object = MibTableColumn
cmplsFrrLogInterface = _CmplsFrrLogInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 2, 1, 3),
    _CmplsFrrLogInterface_Type()
)
cmplsFrrLogInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrLogInterface.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogInterface.setDescription("This object indicates which interface was affected by this FRR event. This value may be set to 0 if mplsFrrConstProtectionMethod is set to oneToOneBackup(0).")


class _CmplsFrrLogEventType_Type(Integer32):
    """Custom type cmplsFrrLogEventType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("protected", 2))
    )


_CmplsFrrLogEventType_Type.__name__ = "Integer32"
_CmplsFrrLogEventType_Object = MibTableColumn
cmplsFrrLogEventType = _CmplsFrrLogEventType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 2, 1, 4),
    _CmplsFrrLogEventType_Type()
)
cmplsFrrLogEventType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrLogEventType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogEventType.setDescription("This object describes what type of fast reroute event occured.")
_CmplsFrrLogEventDuration_Type = TimeTicks
_CmplsFrrLogEventDuration_Object = MibTableColumn
cmplsFrrLogEventDuration = _CmplsFrrLogEventDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 2, 1, 5),
    _CmplsFrrLogEventDuration_Type()
)
cmplsFrrLogEventDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrLogEventDuration.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogEventDuration.setDescription("This object describes the duration of this event.")


class _CmplsFrrLogEventReasonString_Type(OctetString):
    """Custom type cmplsFrrLogEventReasonString based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(128, 128),
    )
    fixed_length = 128


_CmplsFrrLogEventReasonString_Type.__name__ = "OctetString"
_CmplsFrrLogEventReasonString_Object = MibTableColumn
cmplsFrrLogEventReasonString = _CmplsFrrLogEventReasonString_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 1, 2, 1, 6),
    _CmplsFrrLogEventReasonString_Type()
)
cmplsFrrLogEventReasonString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrLogEventReasonString.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogEventReasonString.setDescription("This object contains an implementation-specific explanation of the event.")
_CmplsFrr1to1Objects_ObjectIdentity = ObjectIdentity
cmplsFrr1to1Objects = _CmplsFrr1to1Objects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 2)
)
_CmplsFrrFacObjects_ObjectIdentity = ObjectIdentity
cmplsFrrFacObjects = _CmplsFrrFacObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3)
)
_CmplsFrrFacRouteDBTable_Object = MibTable
cmplsFrrFacRouteDBTable = _CmplsFrrFacRouteDBTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1)
)
if mibBuilder.loadTexts:
    cmplsFrrFacRouteDBTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteDBTable.setReference("Srinivansan, C., and A. Viswanathan, T. Nadeau, MPLS Traffic Engineering Management Information Base Using SMIv2, draft-ietf-mpls-te-mib-06.txt ")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteDBTable.setDescription("The mplsFrrFacRouteDBTable provides information about the fast reroute database. Each entry belongs to an interface, protecting backup tunnel and protected tunnel. MPLS interfaces defined on this node are protected by backup tunnels and are indexed by mplsFrrFacRouteProtectedIndex. Backup tunnels defined to protect the tunnels traversing an interface, and are indexed by mplsFrrFacRouteProtectingTunIndex. Note that the tunnel instance index is not required, since it is implied to be 0, which indicates the tunnel head interface for the protecting tunnel. The protecting tunnel is defined to exist on the PLR in the FRR specification. Protected tunnels are the LSPs that traverse the protected link. These LSPs are uniquely identified by mplsFrrFacRouteProtectedTunIndex, mplsFrrFacRouteProtectedTunInstance, mplsFrrFacRouteProtectedTunIngressLSRId, and mplsFrrFacRouteProtectedTunEgressLSRId.")
_CmplsFrrFacRouteDBEntry_Object = MibTableRow
cmplsFrrFacRouteDBEntry = _CmplsFrrFacRouteDBEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1)
)
cmplsFrrFacRouteDBEntry.setIndexNames(
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectedIfIndex"),
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectingTunIndex"),
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectedTunIndex"),
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectedTunInstance"),
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectedTunIngressLSRId"),
    (0, "CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectedTunEgressLSRId"),
)
if mibBuilder.loadTexts:
    cmplsFrrFacRouteDBEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteDBEntry.setReference("Srinivansan, C., and A. Viswanathan, T. Nadeau, MPLS Label Switch Router Management Information Base Using SMIv2, draft-ietf-mpls-lsr-mib-07.txt Srinivansan, C., and A. Viswanathan, T. Nadeau, MPLS Traffic Engineering Management Information Base Using SMIv2, draft-ietf-mpls-te-mib- 06.txt.")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteDBEntry.setDescription("An entry in the mplsFrrDBTable represents a single protected LSP, protected by a backup tunnel and defined for a specific protected interface. Note that for brevity, managers should consult the mplsTunnelTable present in the MPLS-TE MIB for additional information about the protecting and protected tunnels, and the ifEntry in the IF-MIB for the protected interface.")
_CmplsFrrFacRouteProtectedIfIndex_Type = InterfaceIndex
_CmplsFrrFacRouteProtectedIfIndex_Object = MibTableColumn
cmplsFrrFacRouteProtectedIfIndex = _CmplsFrrFacRouteProtectedIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 1),
    _CmplsFrrFacRouteProtectedIfIndex_Type()
)
cmplsFrrFacRouteProtectedIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedIfIndex.setDescription("Uniquely identifies the interface configured for FRR protection.")
_CmplsFrrFacRouteProtectingTunIndex_Type = MplsTunnelIndex
_CmplsFrrFacRouteProtectingTunIndex_Object = MibTableColumn
cmplsFrrFacRouteProtectingTunIndex = _CmplsFrrFacRouteProtectingTunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 2),
    _CmplsFrrFacRouteProtectingTunIndex_Type()
)
cmplsFrrFacRouteProtectingTunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectingTunIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectingTunIndex.setDescription("Uniquely identifies the mplsTunnelEntry primary index for the tunnel head interface designated to protect the interface as specified in the mplsFrrFacRouteIfProtectedIndex (and all of the tunnels using this interface).")
_CmplsFrrFacRouteProtectedTunIndex_Type = MplsTunnelIndex
_CmplsFrrFacRouteProtectedTunIndex_Object = MibTableColumn
cmplsFrrFacRouteProtectedTunIndex = _CmplsFrrFacRouteProtectedTunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 3),
    _CmplsFrrFacRouteProtectedTunIndex_Type()
)
cmplsFrrFacRouteProtectedTunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunIndex.setDescription("Uniquely identifies an mplsTunnelEntry that is being protected by FRR.")
_CmplsFrrFacRouteProtectedTunInstance_Type = MplsTunnelInstanceIndex
_CmplsFrrFacRouteProtectedTunInstance_Object = MibTableColumn
cmplsFrrFacRouteProtectedTunInstance = _CmplsFrrFacRouteProtectedTunInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 4),
    _CmplsFrrFacRouteProtectedTunInstance_Type()
)
cmplsFrrFacRouteProtectedTunInstance.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunInstance.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunInstance.setDescription("Uniquely identifies an mplsTunnelEntry that is being protected by FRR.")
_CmplsFrrFacRouteProtectedTunIngressLSRId_Type = MplsLsrIdentifier
_CmplsFrrFacRouteProtectedTunIngressLSRId_Object = MibTableColumn
cmplsFrrFacRouteProtectedTunIngressLSRId = _CmplsFrrFacRouteProtectedTunIngressLSRId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 5),
    _CmplsFrrFacRouteProtectedTunIngressLSRId_Type()
)
cmplsFrrFacRouteProtectedTunIngressLSRId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunIngressLSRId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunIngressLSRId.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001 2. Constraint-Based LSP Setup using LDP, Jamoussi (Editor), RFC 3212, January 2002")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunIngressLSRId.setDescription("Uniquely identifies an mplsTunnelEntry that is being protected by FRR.")
_CmplsFrrFacRouteProtectedTunEgressLSRId_Type = MplsLsrIdentifier
_CmplsFrrFacRouteProtectedTunEgressLSRId_Object = MibTableColumn
cmplsFrrFacRouteProtectedTunEgressLSRId = _CmplsFrrFacRouteProtectedTunEgressLSRId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 6),
    _CmplsFrrFacRouteProtectedTunEgressLSRId_Type()
)
cmplsFrrFacRouteProtectedTunEgressLSRId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunEgressLSRId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunEgressLSRId.setDescription("Uniquely identifies an mplsTunnelEntry that is being protected by FRR.")


class _CmplsFrrFacRouteProtectedTunStatus_Type(Integer32):
    """Custom type cmplsFrrFacRouteProtectedTunStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("ready", 2),
          ("partial", 3))
    )


_CmplsFrrFacRouteProtectedTunStatus_Type.__name__ = "Integer32"
_CmplsFrrFacRouteProtectedTunStatus_Object = MibTableColumn
cmplsFrrFacRouteProtectedTunStatus = _CmplsFrrFacRouteProtectedTunStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 7),
    _CmplsFrrFacRouteProtectedTunStatus_Type()
)
cmplsFrrFacRouteProtectedTunStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectedTunStatus.setDescription("Specifies the state of the protected tunnel. active This tunnel's label has been placed in the LFIB and is ready to be applied to incoming packets. ready - This tunnel's label entry has been created but is not yet in the LFIB. partial - This tunnel's label entry as not been fully created.")
_CmplsFrrFacRouteProtectingTunResvBw_Type = MplsBitRate
_CmplsFrrFacRouteProtectingTunResvBw_Object = MibTableColumn
cmplsFrrFacRouteProtectingTunResvBw = _CmplsFrrFacRouteProtectingTunResvBw_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 8),
    _CmplsFrrFacRouteProtectingTunResvBw_Type()
)
cmplsFrrFacRouteProtectingTunResvBw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectingTunResvBw.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectingTunResvBw.setDescription("Specifies the amount of bandwidth in megabytes per second that is actually reserved by the backup tunnel for facility backup. This value is repeated here from the MPLS- TE MIB because the tunnel entry will reveal the bandwidth reserved by the signaling protocol, which is typically 0 for backup tunnels so as to not over-book bandwidth. However, internal reservations are typically made on the PLR, thus this value should be revealed here.")


class _CmplsFrrFacRouteProtectingTunProtectionType_Type(Integer32):
    """Custom type cmplsFrrFacRouteProtectingTunProtectionType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("linkProtection", 0),
          ("nodeProtection", 1))
    )


_CmplsFrrFacRouteProtectingTunProtectionType_Type.__name__ = "Integer32"
_CmplsFrrFacRouteProtectingTunProtectionType_Object = MibTableColumn
cmplsFrrFacRouteProtectingTunProtectionType = _CmplsFrrFacRouteProtectingTunProtectionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 2, 3, 1, 1, 9),
    _CmplsFrrFacRouteProtectingTunProtectionType_Type()
)
cmplsFrrFacRouteProtectingTunProtectionType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectingTunProtectionType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteProtectingTunProtectionType.setDescription("Indicates type of the resource protection.")
_CmplsFrrConformance_ObjectIdentity = ObjectIdentity
cmplsFrrConformance = _CmplsFrrConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3)
)
_CmplsFrrGroups_ObjectIdentity = ObjectIdentity
cmplsFrrGroups = _CmplsFrrGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 1)
)
_CmplsFrrCompliances_ObjectIdentity = ObjectIdentity
cmplsFrrCompliances = _CmplsFrrCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 2)
)

# Managed Objects groups

cmplsFrrScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 1, 1)
)
cmplsFrrScalarGroup.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrDetourIncoming"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrDetourOutgoing"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrDetourOriginating"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrSwitchover"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrNumOfConfIfs"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrActProtectedIfs"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConfProtectingTuns"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrActProtectedTuns"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrActProtectedLSPs"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstProtectionMethod"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrNotifsEnabled"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrLogTableMaxEntries"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrLogTableCurrEntries"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrNotifMaxRate"))
)
if mibBuilder.loadTexts:
    cmplsFrrScalarGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrScalarGroup.setDescription("Objects that are required to gather fast reroute statistics.")

cmplsFrrConstGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 1, 2)
)
cmplsFrrConstGroup.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrConstProtectionMethod"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstSetupPrio"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstHoldingPrio"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstInclAnyAffinity"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstInclAllAffinity"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstExclAllAffinity"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstHopLimit"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstBandwidth"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstRowStatus"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstNumProtectingTunOnIf"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstNumProtectedTunOnIf"))
)
if mibBuilder.loadTexts:
    cmplsFrrConstGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrConstGroup.setDescription("Objects that are required to configure fast reroute constraints at the ingress LSR of the tunnel that requires fast reroute service.")

cmplsFrrLogGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 1, 4)
)
cmplsFrrLogGroup.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrLogEventTime"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrLogInterface"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrLogEventType"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrLogEventDuration"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrLogEventReasonString"))
)
if mibBuilder.loadTexts:
    cmplsFrrLogGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrLogGroup.setDescription("Objects that are required to represent FRR logging information at the detour ingress, transit and egress LSRs.")

cmplsFrrFacRouteDBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 1, 6)
)
cmplsFrrFacRouteDBGroup.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectedTunStatus"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectingTunResvBw"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteProtectingTunProtectionType"))
)
if mibBuilder.loadTexts:
    cmplsFrrFacRouteDBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsFrrFacRouteDBGroup.setDescription("Objects that are required to represent the FRR Facility Route Database information.")


# Notification objects

cmplsFrrProtected = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 0, 1)
)
cmplsFrrProtected.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrConstNumProtectingTunOnIf"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstNumProtectedTunOnIf"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstBandwidth"))
)
if mibBuilder.loadTexts:
    cmplsFrrProtected.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsFrrProtected.setDescription("This notification is generated when a tunnel running over an interface as specified in the mplsFrrConstTable is initially protected by the backup tunnel also specified in the cmplsFrrConstTable. This notification should not be generated for each subsequent tunnel that is backed up by the FRR feature on this LSR, as this may result in potential scaling issues with regard to LSR performance and network loading. Note also that notifications MUST be generated in accordance with the cmplsFrrNotifMaxRate.")

cmplsFrrUnProtected = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 0, 2)
)
cmplsFrrUnProtected.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrConstNumProtectingTunOnIf"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstNumProtectedTunOnIf"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstBandwidth"))
)
if mibBuilder.loadTexts:
    cmplsFrrUnProtected.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsFrrUnProtected.setDescription("This notification is generated when the final tunnel that is being protected by a backup tunnel as specified in the cmplsFrrConstTable is restored to normal operation. This notification should not be generated for each restored tunnel, as this may result in potential scaling issues with regard to LSR performance and network loading. Note also that notifications MUST be generated in accordance with the cmplsFrrNotifMaxRate.")


# Notifications groups

cmplsFrrNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 1, 7)
)
cmplsFrrNotifGroup.setObjects(
    ("CISCO-IETF-FRR-MIB", "cmplsFrrProtected")
)
if mibBuilder.loadTexts:
    cmplsFrrNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsFrrNotifGroup.setDescription("Objects that are required to represent FRR notifications.")

cmplsFrrNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 1, 8)
)
cmplsFrrNotifGroupRev1.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrProtected"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrUnProtected"))
)
if mibBuilder.loadTexts:
    cmplsFrrNotifGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsFrrNotifGroupRev1.setDescription("Objects that are required to represent FRR notifications.")


# Agent capabilities


# Module compliance

cmplsFrrModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 2, 1)
)
cmplsFrrModuleCompliance.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrScalarGroup"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstGroup"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrLogGroup"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteDBGroup"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrNotifGroup"))
)
if mibBuilder.loadTexts:
    cmplsFrrModuleCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsFrrModuleCompliance.setDescription("Compliance statements for agents that support the MPLS FRR MIB.")

cmplsFrrModuleComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 98, 3, 2, 2)
)
cmplsFrrModuleComplianceRev1.setObjects(
      *(("CISCO-IETF-FRR-MIB", "cmplsFrrScalarGroup"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrConstGroup"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrLogGroup"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrFacRouteDBGroup"),
        ("CISCO-IETF-FRR-MIB", "cmplsFrrNotifGroupRev1"))
)
if mibBuilder.loadTexts:
    cmplsFrrModuleComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsFrrModuleComplianceRev1.setDescription("Compliance statements for agents that support the MPLS FRR MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-FRR-MIB",
    **{"MplsFrrDetourIndex": MplsFrrDetourIndex,
       "cmplsFrrMIB": cmplsFrrMIB,
       "cmplsFrrNotif": cmplsFrrNotif,
       "cmplsFrrProtected": cmplsFrrProtected,
       "cmplsFrrUnProtected": cmplsFrrUnProtected,
       "cmplsFrrScalars": cmplsFrrScalars,
       "cmplsFrrDetourIncoming": cmplsFrrDetourIncoming,
       "cmplsFrrDetourOutgoing": cmplsFrrDetourOutgoing,
       "cmplsFrrDetourOriginating": cmplsFrrDetourOriginating,
       "cmplsFrrSwitchover": cmplsFrrSwitchover,
       "cmplsFrrNumOfConfIfs": cmplsFrrNumOfConfIfs,
       "cmplsFrrActProtectedIfs": cmplsFrrActProtectedIfs,
       "cmplsFrrConfProtectingTuns": cmplsFrrConfProtectingTuns,
       "cmplsFrrActProtectedTuns": cmplsFrrActProtectedTuns,
       "cmplsFrrActProtectedLSPs": cmplsFrrActProtectedLSPs,
       "cmplsFrrConstProtectionMethod": cmplsFrrConstProtectionMethod,
       "cmplsFrrNotifsEnabled": cmplsFrrNotifsEnabled,
       "cmplsFrrLogTableMaxEntries": cmplsFrrLogTableMaxEntries,
       "cmplsFrrLogTableCurrEntries": cmplsFrrLogTableCurrEntries,
       "cmplsFrrNotifMaxRate": cmplsFrrNotifMaxRate,
       "cmplsFrrObjects": cmplsFrrObjects,
       "cmplsFrrGeneralObjects": cmplsFrrGeneralObjects,
       "cmplsFrrConstTable": cmplsFrrConstTable,
       "cmplsFrrConstEntry": cmplsFrrConstEntry,
       "cmplsFrrConstIfIndex": cmplsFrrConstIfIndex,
       "cmplsFrrConstTunnelIndex": cmplsFrrConstTunnelIndex,
       "cmplsFrrConstTunnelInstance": cmplsFrrConstTunnelInstance,
       "cmplsFrrConstSetupPrio": cmplsFrrConstSetupPrio,
       "cmplsFrrConstHoldingPrio": cmplsFrrConstHoldingPrio,
       "cmplsFrrConstInclAnyAffinity": cmplsFrrConstInclAnyAffinity,
       "cmplsFrrConstInclAllAffinity": cmplsFrrConstInclAllAffinity,
       "cmplsFrrConstExclAllAffinity": cmplsFrrConstExclAllAffinity,
       "cmplsFrrConstHopLimit": cmplsFrrConstHopLimit,
       "cmplsFrrConstBandwidth": cmplsFrrConstBandwidth,
       "cmplsFrrConstRowStatus": cmplsFrrConstRowStatus,
       "cmplsFrrConstNumProtectingTunOnIf": cmplsFrrConstNumProtectingTunOnIf,
       "cmplsFrrConstNumProtectedTunOnIf": cmplsFrrConstNumProtectedTunOnIf,
       "cmplsFrrLogTable": cmplsFrrLogTable,
       "cmplsFrrLogEntry": cmplsFrrLogEntry,
       "cmplsFrrLogIndex": cmplsFrrLogIndex,
       "cmplsFrrLogEventTime": cmplsFrrLogEventTime,
       "cmplsFrrLogInterface": cmplsFrrLogInterface,
       "cmplsFrrLogEventType": cmplsFrrLogEventType,
       "cmplsFrrLogEventDuration": cmplsFrrLogEventDuration,
       "cmplsFrrLogEventReasonString": cmplsFrrLogEventReasonString,
       "cmplsFrr1to1Objects": cmplsFrr1to1Objects,
       "cmplsFrrFacObjects": cmplsFrrFacObjects,
       "cmplsFrrFacRouteDBTable": cmplsFrrFacRouteDBTable,
       "cmplsFrrFacRouteDBEntry": cmplsFrrFacRouteDBEntry,
       "cmplsFrrFacRouteProtectedIfIndex": cmplsFrrFacRouteProtectedIfIndex,
       "cmplsFrrFacRouteProtectingTunIndex": cmplsFrrFacRouteProtectingTunIndex,
       "cmplsFrrFacRouteProtectedTunIndex": cmplsFrrFacRouteProtectedTunIndex,
       "cmplsFrrFacRouteProtectedTunInstance": cmplsFrrFacRouteProtectedTunInstance,
       "cmplsFrrFacRouteProtectedTunIngressLSRId": cmplsFrrFacRouteProtectedTunIngressLSRId,
       "cmplsFrrFacRouteProtectedTunEgressLSRId": cmplsFrrFacRouteProtectedTunEgressLSRId,
       "cmplsFrrFacRouteProtectedTunStatus": cmplsFrrFacRouteProtectedTunStatus,
       "cmplsFrrFacRouteProtectingTunResvBw": cmplsFrrFacRouteProtectingTunResvBw,
       "cmplsFrrFacRouteProtectingTunProtectionType": cmplsFrrFacRouteProtectingTunProtectionType,
       "cmplsFrrConformance": cmplsFrrConformance,
       "cmplsFrrGroups": cmplsFrrGroups,
       "cmplsFrrScalarGroup": cmplsFrrScalarGroup,
       "cmplsFrrConstGroup": cmplsFrrConstGroup,
       "cmplsFrrLogGroup": cmplsFrrLogGroup,
       "cmplsFrrFacRouteDBGroup": cmplsFrrFacRouteDBGroup,
       "cmplsFrrNotifGroup": cmplsFrrNotifGroup,
       "cmplsFrrNotifGroupRev1": cmplsFrrNotifGroupRev1,
       "cmplsFrrCompliances": cmplsFrrCompliances,
       "cmplsFrrModuleCompliance": cmplsFrrModuleCompliance,
       "cmplsFrrModuleComplianceRev1": cmplsFrrModuleComplianceRev1}
)
