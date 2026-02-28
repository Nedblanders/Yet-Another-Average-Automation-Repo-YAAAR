# SNMP MIB module (CISCO-RPMS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RPMS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:44 2026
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

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoRpmsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84)
)
if mibBuilder.loadTexts:
    ciscoRpmsMIB.setRevisions(
        ("2002-04-17 00:00",
         "2001-11-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRpmsMIB.setLastUpdated("200204170000Z")
if mibBuilder.loadTexts:
    ciscoRpmsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRpmsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-rpms@cisco.com")
if mibBuilder.loadTexts:
    ciscoRpmsMIB.setDescription("This MIB contains objects pertinent to a Resource Policy Management System (RPMS) server. RPMS is a key component of Cisco Any Service Any Port (ASAP) solution and provides the ability to dynamically share resources across network access servers (NAS). RPMS enables enforcement of Service Level Agreements(SLA) between wholesale providers and their customers. Such SLA enforcement is done at call pre-authentication stage. An SLA is conceptually a set of clauses (limits) that dictate how voice, dial and/or virtual private data network (VPDN) services will be provided by the wholesaler. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoRpmsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoRpmsMIBObjects = _CiscoRpmsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1)
)
_CrpmsSystem_ObjectIdentity = ObjectIdentity
crpmsSystem = _CrpmsSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 1)
)
_CrpmsSubsystemTable_Object = MibTable
crpmsSubsystemTable = _CrpmsSubsystemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 1, 1)
)
if mibBuilder.loadTexts:
    crpmsSubsystemTable.setStatus("current")
if mibBuilder.loadTexts:
    crpmsSubsystemTable.setDescription("This table contains currently working RPMS subsystems. Each row contains the name of the subsystem and its uptime since last initialization.")
_CrpmsSubsystemEntry_Object = MibTableRow
crpmsSubsystemEntry = _CrpmsSubsystemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 1, 1, 1)
)
crpmsSubsystemEntry.setIndexNames(
    (0, "CISCO-RPMS-MIB", "crpmsSubsystemIndex"),
)
if mibBuilder.loadTexts:
    crpmsSubsystemEntry.setStatus("current")
if mibBuilder.loadTexts:
    crpmsSubsystemEntry.setDescription("A subsystem entry contains information of a RPMS subsystem. At the system startup, if a subsystem fails to initialize itself, it will not appear in this table. If a subsystem becomes unavailable, its corresponding row will be removed from this table.")


class _CrpmsSubsystemIndex_Type(Unsigned32):
    """Custom type crpmsSubsystemIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CrpmsSubsystemIndex_Type.__name__ = "Unsigned32"
_CrpmsSubsystemIndex_Object = MibTableColumn
crpmsSubsystemIndex = _CrpmsSubsystemIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 1, 1, 1, 1),
    _CrpmsSubsystemIndex_Type()
)
crpmsSubsystemIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crpmsSubsystemIndex.setStatus("current")
if mibBuilder.loadTexts:
    crpmsSubsystemIndex.setDescription("An unique value, greater than zero, for each subsystem. It is recommended that values are assigned contiguously starting from 1.")


class _CrpmsSubsystemName_Type(SnmpAdminString):
    """Custom type crpmsSubsystemName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_CrpmsSubsystemName_Type.__name__ = "SnmpAdminString"
_CrpmsSubsystemName_Object = MibTableColumn
crpmsSubsystemName = _CrpmsSubsystemName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 1, 1, 1, 2),
    _CrpmsSubsystemName_Type()
)
crpmsSubsystemName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsSubsystemName.setStatus("current")
if mibBuilder.loadTexts:
    crpmsSubsystemName.setDescription("The name of the subsystem entry.")
_CrpmsSubsystemUptime_Type = TimeStamp
_CrpmsSubsystemUptime_Object = MibTableColumn
crpmsSubsystemUptime = _CrpmsSubsystemUptime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 1, 1, 1, 3),
    _CrpmsSubsystemUptime_Type()
)
crpmsSubsystemUptime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsSubsystemUptime.setStatus("current")
if mibBuilder.loadTexts:
    crpmsSubsystemUptime.setDescription("The time (in hundredths of a second) since the subsystem was last (re)initialized.")
_CrpmsCustomerProfile_ObjectIdentity = ObjectIdentity
crpmsCustomerProfile = _CrpmsCustomerProfile_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2)
)
_CrpmsCpTable_Object = MibTable
crpmsCpTable = _CrpmsCpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1)
)
if mibBuilder.loadTexts:
    crpmsCpTable.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpTable.setDescription("The customer profile table contains information about all SLAs hosted on an SLA Server.")
_CrpmsCpEntry_Object = MibTableRow
crpmsCpEntry = _CrpmsCpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1)
)
crpmsCpEntry.setIndexNames(
    (1, "CISCO-RPMS-MIB", "crpmsCpName"),
)
if mibBuilder.loadTexts:
    crpmsCpEntry.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpEntry.setDescription("A customer profile (Cp) entry contains information about a specific customer. A customer profile is a set of limits associated with a customer. These limits control how RPMS will respond to an incoming call under various scenarios.")


class _CrpmsCpName_Type(SnmpAdminString):
    """Custom type crpmsCpName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_CrpmsCpName_Type.__name__ = "SnmpAdminString"
_CrpmsCpName_Object = MibTableColumn
crpmsCpName = _CrpmsCpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 1),
    _CrpmsCpName_Type()
)
crpmsCpName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crpmsCpName.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpName.setDescription("The name of the customer profile. This name uniquely identifies the customer profile in the RPMS system.")


class _CrpmsCpLimit_Type(Unsigned32):
    """Custom type crpmsCpLimit based on Unsigned32"""
    defaultValue = 0


_CrpmsCpLimit_Type.__name__ = "Unsigned32"
_CrpmsCpLimit_Object = MibTableColumn
crpmsCpLimit = _CrpmsCpLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 2),
    _CrpmsCpLimit_Type()
)
crpmsCpLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsCpLimit.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpLimit.setDescription("The maximum number of concurrent calls allowed in this customer profile. Once this limit is exceeded, RPMS will reject any new calls unless an overflow limit (crpmsCpOverflowLimit) is configured for this customer.")


class _CrpmsCpOverflowLimit_Type(Unsigned32):
    """Custom type crpmsCpOverflowLimit based on Unsigned32"""
    defaultValue = 0


_CrpmsCpOverflowLimit_Type.__name__ = "Unsigned32"
_CrpmsCpOverflowLimit_Object = MibTableColumn
crpmsCpOverflowLimit = _CrpmsCpOverflowLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 3),
    _CrpmsCpOverflowLimit_Type()
)
crpmsCpOverflowLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsCpOverflowLimit.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpOverflowLimit.setDescription("The maximum number of calls allowed after the customer profile limit(crpmsCpLimit) has been reached. Such calls are termed overflow calls.")
_CrpmsCpActiveCalls_Type = Gauge32
_CrpmsCpActiveCalls_Object = MibTableColumn
crpmsCpActiveCalls = _CrpmsCpActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 4),
    _CrpmsCpActiveCalls_Type()
)
crpmsCpActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsCpActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpActiveCalls.setDescription("Number of current active calls for this customer profile.")
_CrpmsCpActiveOverflowCalls_Type = Gauge32
_CrpmsCpActiveOverflowCalls_Object = MibTableColumn
crpmsCpActiveOverflowCalls = _CrpmsCpActiveOverflowCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 5),
    _CrpmsCpActiveOverflowCalls_Type()
)
crpmsCpActiveOverflowCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsCpActiveOverflowCalls.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpActiveOverflowCalls.setDescription("Number of current active overflow calls for this customer profile.")
_CrpmsCpAttemptedCalls_Type = Counter32
_CrpmsCpAttemptedCalls_Object = MibTableColumn
crpmsCpAttemptedCalls = _CrpmsCpAttemptedCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 6),
    _CrpmsCpAttemptedCalls_Type()
)
crpmsCpAttemptedCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsCpAttemptedCalls.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpAttemptedCalls.setDescription("Total number of attempted calls (both successful and failed) for this customer profile.")
_CrpmsCpAttemptedOverflowCalls_Type = Counter32
_CrpmsCpAttemptedOverflowCalls_Object = MibTableColumn
crpmsCpAttemptedOverflowCalls = _CrpmsCpAttemptedOverflowCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 7),
    _CrpmsCpAttemptedOverflowCalls_Type()
)
crpmsCpAttemptedOverflowCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsCpAttemptedOverflowCalls.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpAttemptedOverflowCalls.setDescription("Number of attempted overflow calls (both successful and failed) for this customer profile.")
_CrpmsCpRejections_Type = Counter32
_CrpmsCpRejections_Object = MibTableColumn
crpmsCpRejections = _CrpmsCpRejections_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 8),
    _CrpmsCpRejections_Type()
)
crpmsCpRejections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsCpRejections.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpRejections.setDescription("Total number of rejected calls for this customer profile (crpmsCpOverflowRejections plus rejections due to unavailable resources).")
_CrpmsCpOverflowRejections_Type = Counter32
_CrpmsCpOverflowRejections_Object = MibTableColumn
crpmsCpOverflowRejections = _CrpmsCpOverflowRejections_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 9),
    _CrpmsCpOverflowRejections_Type()
)
crpmsCpOverflowRejections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsCpOverflowRejections.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpOverflowRejections.setDescription("Number of rejected overflow calls for this customer profile.")


class _CrpmsCpLimitThreshold_Type(Unsigned32):
    """Custom type crpmsCpLimitThreshold based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrpmsCpLimitThreshold_Type.__name__ = "Unsigned32"
_CrpmsCpLimitThreshold_Object = MibTableColumn
crpmsCpLimitThreshold = _CrpmsCpLimitThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 10),
    _CrpmsCpLimitThreshold_Type()
)
crpmsCpLimitThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsCpLimitThreshold.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpLimitThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    crpmsCpLimitThreshold.setDescription("A threshold defined for the customer profile limit (crpmsCpLimit). It represents the percentage of the limit which, when crossed triggers a crpmsRisingAlarm or a crpmsFallingAlarm notification (refer to the notification definitions in this MIB for more details). A value of 100 percent cannot be exceeded and therefore disables this threshold setting. A value of 0 percent is always exceeded. ")


class _CrpmsCpOverflowLimitThreshold_Type(Unsigned32):
    """Custom type crpmsCpOverflowLimitThreshold based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrpmsCpOverflowLimitThreshold_Type.__name__ = "Unsigned32"
_CrpmsCpOverflowLimitThreshold_Object = MibTableColumn
crpmsCpOverflowLimitThreshold = _CrpmsCpOverflowLimitThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 11),
    _CrpmsCpOverflowLimitThreshold_Type()
)
crpmsCpOverflowLimitThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsCpOverflowLimitThreshold.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpOverflowLimitThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    crpmsCpOverflowLimitThreshold.setDescription("A threshold defined for the customer profile overflow limit (crpmsCpOverflowLimit). It represents the percentage of the limit that when exceeded triggers a crpmsRisingAlarm or a crpmsFallingAlarm notification (refer to the notification definitions in this MIB for more details). A value of 100 percent cannot be exceeded and therefore disables this threshold setting. A value of 0 percent is always exceeded. ")


class _CrpmsCpCallRejectionThreshold_Type(Unsigned32):
    """Custom type crpmsCpCallRejectionThreshold based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrpmsCpCallRejectionThreshold_Type.__name__ = "Unsigned32"
_CrpmsCpCallRejectionThreshold_Object = MibTableColumn
crpmsCpCallRejectionThreshold = _CrpmsCpCallRejectionThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 12),
    _CrpmsCpCallRejectionThreshold_Type()
)
crpmsCpCallRejectionThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsCpCallRejectionThreshold.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpCallRejectionThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    crpmsCpCallRejectionThreshold.setDescription("A threshold defined for the number of customer profile rejected calls (crpmsCpRejections) as a percentage of the number of attempted calls (crpmsCpAttemptedCalls) which, when crossed, triggers a crpmsRisingAlarm or crpmsFallingAlarm notification (refer to the notification definitions in this MIB for more details). A value of 100 percent cannot be exceeded and therefore disables this threshold setting. A value of 0 percent is always exceeded. ")


class _CrpmsCpOverflowRejectThreshold_Type(Unsigned32):
    """Custom type crpmsCpOverflowRejectThreshold based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrpmsCpOverflowRejectThreshold_Type.__name__ = "Unsigned32"
_CrpmsCpOverflowRejectThreshold_Object = MibTableColumn
crpmsCpOverflowRejectThreshold = _CrpmsCpOverflowRejectThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 13),
    _CrpmsCpOverflowRejectThreshold_Type()
)
crpmsCpOverflowRejectThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsCpOverflowRejectThreshold.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpOverflowRejectThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    crpmsCpOverflowRejectThreshold.setDescription("A threshold defined for the number of customer profile rejected overflow calls (crpmsCpOverflowRejections) as a percentage of the number of attempted overflow calls (crpmsCpAttemptedOverflowCalls) which, when crossed, triggers a crpmsRisingAlarm or a crpmsFallingAlarm notification (refer to the notification definitions in this MIB for more details). A value of 100 percent cannot be exceeded and therefore disables this threshold setting. A value of 0 percent is always exceeded. ")
_CrpmsCpEntryStatus_Type = RowStatus
_CrpmsCpEntryStatus_Object = MibTableColumn
crpmsCpEntryStatus = _CrpmsCpEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 2, 1, 1, 14),
    _CrpmsCpEntryStatus_Type()
)
crpmsCpEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsCpEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpEntryStatus.setDescription("Used to create, delete or modify this row. None of the columnar objects can be modified except this one, when the row is active.")
_CrpmsVpdn_ObjectIdentity = ObjectIdentity
crpmsVpdn = _CrpmsVpdn_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3)
)
_CrpmsVpdnGroupTable_Object = MibTable
crpmsVpdnGroupTable = _CrpmsVpdnGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1)
)
if mibBuilder.loadTexts:
    crpmsVpdnGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroupTable.setDescription("A VPDN group manages a number of sessions. A VPDN session may use a MLP link, which is contained within a particular MLP bundle. A VPDN group has a limit of maximal sessions, the number of bundles that this VPDN group can allocate, and the number of links for each bundle. The VPDN group table contains information about VPDN group of a RPMS server, each group a row. If a row is added or removed, its corresponding row in the crpmsVpdnGroupCpTable has to be added or removed as well.")
_CrpmsVpdnGroupEntry_Object = MibTableRow
crpmsVpdnGroupEntry = _CrpmsVpdnGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1)
)
crpmsVpdnGroupEntry.setIndexNames(
    (1, "CISCO-RPMS-MIB", "crpmsVpdnGroupName"),
)
if mibBuilder.loadTexts:
    crpmsVpdnGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroupEntry.setDescription("A VPDN group entry contains information about a specific VPDN group. VPDN groups contain the necessary setting to establish a VPDN session (tunneling protocol, home gateway information, and other data) as well as limits on various parameters (maximum concurrent sessions, MLP bundles, etc.).")


class _CrpmsVpdnGroupName_Type(SnmpAdminString):
    """Custom type crpmsVpdnGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_CrpmsVpdnGroupName_Type.__name__ = "SnmpAdminString"
_CrpmsVpdnGroupName_Object = MibTableColumn
crpmsVpdnGroupName = _CrpmsVpdnGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 1),
    _CrpmsVpdnGroupName_Type()
)
crpmsVpdnGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crpmsVpdnGroupName.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroupName.setDescription("The name of the VPDN group. This name uniquely identifies a VPDN group in the RPMS system.")
_CrpmsVpdnTunnelId_Type = SnmpAdminString
_CrpmsVpdnTunnelId_Object = MibTableColumn
crpmsVpdnTunnelId = _CrpmsVpdnTunnelId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 2),
    _CrpmsVpdnTunnelId_Type()
)
crpmsVpdnTunnelId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsVpdnTunnelId.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnTunnelId.setDescription("The tunnel Id of the VPDN group. For Cisco IOS 12.05T and later, the tunnel id matches the remote name configured on the HGW router. The following is an example: vpdn-group 1 accept dialin l2tp virtual-template 1 remote isp1 local name hg For old Cisco IOS releases, the tunnel id matches the incoming statement: vpdn incoming isp1 hgw virtual-template 1 In above examples, the object has the value isp1. ")


class _CrpmsVpdnTunnelProtocol_Type(Integer32):
    """Custom type crpmsVpdnTunnelProtocol based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("l2f", 1),
          ("l2tp", 2))
    )


_CrpmsVpdnTunnelProtocol_Type.__name__ = "Integer32"
_CrpmsVpdnTunnelProtocol_Object = MibTableColumn
crpmsVpdnTunnelProtocol = _CrpmsVpdnTunnelProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 3),
    _CrpmsVpdnTunnelProtocol_Type()
)
crpmsVpdnTunnelProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsVpdnTunnelProtocol.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnTunnelProtocol.setDescription("The protocol used by the tunnel of the VPDN group. There are only 2 possible value: l2f - Layer 2 Forwarding Protocol l2tp - Layer 2 Tunneling Protocol ")


class _CrpmsVpdnLimit_Type(Unsigned32):
    """Custom type crpmsVpdnLimit based on Unsigned32"""
    defaultValue = 0


_CrpmsVpdnLimit_Type.__name__ = "Unsigned32"
_CrpmsVpdnLimit_Object = MibTableColumn
crpmsVpdnLimit = _CrpmsVpdnLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 4),
    _CrpmsVpdnLimit_Type()
)
crpmsVpdnLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsVpdnLimit.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnLimit.setDescription("Limit of the resource pool for this VPDN group.")


class _CrpmsVpdnOverflowLimit_Type(Unsigned32):
    """Custom type crpmsVpdnOverflowLimit based on Unsigned32"""
    defaultValue = 0


_CrpmsVpdnOverflowLimit_Type.__name__ = "Unsigned32"
_CrpmsVpdnOverflowLimit_Object = MibTableColumn
crpmsVpdnOverflowLimit = _CrpmsVpdnOverflowLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 5),
    _CrpmsVpdnOverflowLimit_Type()
)
crpmsVpdnOverflowLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsVpdnOverflowLimit.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnOverflowLimit.setDescription("Limit of the overflow pool for this VPDN group.")


class _CrpmsVpdnMlpBundleLimit_Type(Unsigned32):
    """Custom type crpmsVpdnMlpBundleLimit based on Unsigned32"""
    defaultValue = 0


_CrpmsVpdnMlpBundleLimit_Type.__name__ = "Unsigned32"
_CrpmsVpdnMlpBundleLimit_Object = MibTableColumn
crpmsVpdnMlpBundleLimit = _CrpmsVpdnMlpBundleLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 6),
    _CrpmsVpdnMlpBundleLimit_Type()
)
crpmsVpdnMlpBundleLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsVpdnMlpBundleLimit.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnMlpBundleLimit.setDescription("Limit of MLP (multilink protocol) bundles for this VPDN group.")


class _CrpmsVpdnLinksPerBundleLimit_Type(Unsigned32):
    """Custom type crpmsVpdnLinksPerBundleLimit based on Unsigned32"""
    defaultValue = 0


_CrpmsVpdnLinksPerBundleLimit_Type.__name__ = "Unsigned32"
_CrpmsVpdnLinksPerBundleLimit_Object = MibTableColumn
crpmsVpdnLinksPerBundleLimit = _CrpmsVpdnLinksPerBundleLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 7),
    _CrpmsVpdnLinksPerBundleLimit_Type()
)
crpmsVpdnLinksPerBundleLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsVpdnLinksPerBundleLimit.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnLinksPerBundleLimit.setDescription("Limit of links per bundle for this VPDN group.")
_CrpmsVpdnBundles_Type = Gauge32
_CrpmsVpdnBundles_Object = MibTableColumn
crpmsVpdnBundles = _CrpmsVpdnBundles_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 8),
    _CrpmsVpdnBundles_Type()
)
crpmsVpdnBundles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsVpdnBundles.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnBundles.setDescription("The number of active MLP bundles in the tunnel of the VPDN group.")
_CrpmsVpdnActiveCalls_Type = Gauge32
_CrpmsVpdnActiveCalls_Object = MibTableColumn
crpmsVpdnActiveCalls = _CrpmsVpdnActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 9),
    _CrpmsVpdnActiveCalls_Type()
)
crpmsVpdnActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsVpdnActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnActiveCalls.setDescription("The number of active calls that belong to this VPDN group.")
_CrpmsVpdnActiveOverflowCalls_Type = Gauge32
_CrpmsVpdnActiveOverflowCalls_Object = MibTableColumn
crpmsVpdnActiveOverflowCalls = _CrpmsVpdnActiveOverflowCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 10),
    _CrpmsVpdnActiveOverflowCalls_Type()
)
crpmsVpdnActiveOverflowCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsVpdnActiveOverflowCalls.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnActiveOverflowCalls.setDescription("The number of active overflow calls that belong to this VPDN group.")
_CrpmsVpdnRejections_Type = Counter32
_CrpmsVpdnRejections_Object = MibTableColumn
crpmsVpdnRejections = _CrpmsVpdnRejections_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 11),
    _CrpmsVpdnRejections_Type()
)
crpmsVpdnRejections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsVpdnRejections.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnRejections.setDescription("The number of calls rejected because one of the group limits (crpmsVpdnOverflowLimit, crpmsVpdnMlpBundleLimit and crpmsVpdnLinksPerBundleLimit) was exceeded.")
_CrpmsVpdnSizeRejections_Type = Counter32
_CrpmsVpdnSizeRejections_Object = MibTableColumn
crpmsVpdnSizeRejections = _CrpmsVpdnSizeRejections_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 12),
    _CrpmsVpdnSizeRejections_Type()
)
crpmsVpdnSizeRejections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crpmsVpdnSizeRejections.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnSizeRejections.setDescription("The number of rejected calls of the VPDN group, because the max allowed size limit (crpmsVpdnOverflowLimit + crpmsVpdnLimit) was exceeded.")


class _CrpmsVpdnLimitThreshold_Type(Unsigned32):
    """Custom type crpmsVpdnLimitThreshold based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrpmsVpdnLimitThreshold_Type.__name__ = "Unsigned32"
_CrpmsVpdnLimitThreshold_Object = MibTableColumn
crpmsVpdnLimitThreshold = _CrpmsVpdnLimitThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 13),
    _CrpmsVpdnLimitThreshold_Type()
)
crpmsVpdnLimitThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsVpdnLimitThreshold.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnLimitThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    crpmsVpdnLimitThreshold.setDescription("A threshold defined for the vpdn group limit (crpmsVpdnLimit) which, when crossed, triggers a crpmsRisingAlarm or a crpmsFallingAlarm notification (refer to the notification definitions in this MIB for more details). A value of 100 percent cannot be exceeded and therefore disables this threshold setting. A value of 0 percent is always exceeded. ")
_CrpmsVpdnEntryStatus_Type = RowStatus
_CrpmsVpdnEntryStatus_Object = MibTableColumn
crpmsVpdnEntryStatus = _CrpmsVpdnEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 1, 1, 14),
    _CrpmsVpdnEntryStatus_Type()
)
crpmsVpdnEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsVpdnEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnEntryStatus.setDescription("Used to create, delete or modify this row. None of the columnar objects can be modified except this one, when the row is active.")
_CrpmsVpdnGroupCpTable_Object = MibTable
crpmsVpdnGroupCpTable = _CrpmsVpdnGroupCpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 2)
)
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpTable.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpTable.setDescription("A VPDN group can be associated with a number of customer profiles, this table represents this relationship. It's double indexed by index of crpmsVpdnGroupTable and index of crpmsCpTable. If rows are added to or removed from one of two tables, Its corresponding row(s) in this table will be added or removed as well.")
_CrpmsVpdnGroupCpEntry_Object = MibTableRow
crpmsVpdnGroupCpEntry = _CrpmsVpdnGroupCpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 2, 1)
)
crpmsVpdnGroupCpEntry.setIndexNames(
    (0, "CISCO-RPMS-MIB", "crpmsVpdnGroupCpVpdnGroupName"),
    (1, "CISCO-RPMS-MIB", "crpmsVpdnGroupCpCpName"),
)
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpEntry.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpEntry.setDescription("A VPDN group customer profile entry contains information of SLA associated with this VPDN group.")


class _CrpmsVpdnGroupCpVpdnGroupName_Type(SnmpAdminString):
    """Custom type crpmsVpdnGroupCpVpdnGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_CrpmsVpdnGroupCpVpdnGroupName_Type.__name__ = "SnmpAdminString"
_CrpmsVpdnGroupCpVpdnGroupName_Object = MibTableColumn
crpmsVpdnGroupCpVpdnGroupName = _CrpmsVpdnGroupCpVpdnGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 2, 1, 1),
    _CrpmsVpdnGroupCpVpdnGroupName_Type()
)
crpmsVpdnGroupCpVpdnGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpVpdnGroupName.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpVpdnGroupName.setDescription("The name of VPDN groups in the table.")


class _CrpmsVpdnGroupCpCpName_Type(SnmpAdminString):
    """Custom type crpmsVpdnGroupCpCpName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_CrpmsVpdnGroupCpCpName_Type.__name__ = "SnmpAdminString"
_CrpmsVpdnGroupCpCpName_Object = MibTableColumn
crpmsVpdnGroupCpCpName = _CrpmsVpdnGroupCpCpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 2, 1, 2),
    _CrpmsVpdnGroupCpCpName_Type()
)
crpmsVpdnGroupCpCpName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpCpName.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpCpName.setDescription("The name of customer profile in the table.")
_CrpmsVpdnGroupCpEntryStatus_Type = RowStatus
_CrpmsVpdnGroupCpEntryStatus_Object = MibTableColumn
crpmsVpdnGroupCpEntryStatus = _CrpmsVpdnGroupCpEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 3, 2, 1, 3),
    _CrpmsVpdnGroupCpEntryStatus_Type()
)
crpmsVpdnGroupCpEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroupCpEntryStatus.setDescription("Used to create, delete or modify this row. None of the columnar objects can be modified except this one, when the row is active.")
_CrpmsNotif_ObjectIdentity = ObjectIdentity
crpmsNotif = _CrpmsNotif_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 4)
)
_CrpmsAlarmObject_Type = ObjectIdentifier
_CrpmsAlarmObject_Object = MibScalar
crpmsAlarmObject = _CrpmsAlarmObject_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 4, 1),
    _CrpmsAlarmObject_Type()
)
crpmsAlarmObject.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crpmsAlarmObject.setStatus("current")
if mibBuilder.loadTexts:
    crpmsAlarmObject.setDescription("The object identifier of the destination object related to the notification. For example, if crpmsCpLimitThreshold is crossed, this variable should have the OID of crpmsCpLimit.")
_CrpmsAlarmValue_Type = Unsigned32
_CrpmsAlarmValue_Object = MibScalar
crpmsAlarmValue = _CrpmsAlarmValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 4, 2),
    _CrpmsAlarmValue_Type()
)
crpmsAlarmValue.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crpmsAlarmValue.setStatus("current")
if mibBuilder.loadTexts:
    crpmsAlarmValue.setDescription("The current value that caused the threshold alarm to be sent.")
_CrpmsAlarmThresholdObject_Type = ObjectIdentifier
_CrpmsAlarmThresholdObject_Object = MibScalar
crpmsAlarmThresholdObject = _CrpmsAlarmThresholdObject_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 1, 4, 3),
    _CrpmsAlarmThresholdObject_Type()
)
crpmsAlarmThresholdObject.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crpmsAlarmThresholdObject.setStatus("current")
if mibBuilder.loadTexts:
    crpmsAlarmThresholdObject.setDescription("The object identifier of the Threshold that is related to the notification. For example, if crpmsCpLimitThreshold is crossed, this variable should have the OID of crpmsCpLimitThreshold.")
_CiscoRpmsMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoRpmsMIBNotificationPrefix = _CiscoRpmsMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 2)
)
_CiscoRpmsMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoRpmsMIBNotifications = _CiscoRpmsMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 2, 0)
)
_CiscoRpmsMIBConformance_ObjectIdentity = ObjectIdentity
ciscoRpmsMIBConformance = _CiscoRpmsMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3)
)
_CiscoRpmsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoRpmsMIBCompliances = _CiscoRpmsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3, 1)
)
_CiscoRpmsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoRpmsMIBGroups = _CiscoRpmsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3, 2)
)

# Managed Objects groups

crpmsSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3, 2, 1)
)
crpmsSystemGroup.setObjects(
      *(("CISCO-RPMS-MIB", "crpmsSubsystemName"),
        ("CISCO-RPMS-MIB", "crpmsSubsystemUptime"))
)
if mibBuilder.loadTexts:
    crpmsSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    crpmsSystemGroup.setDescription("This group contains a table providing the general system level information.")

crpmsCpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3, 2, 2)
)
crpmsCpGroup.setObjects(
      *(("CISCO-RPMS-MIB", "crpmsCpLimit"),
        ("CISCO-RPMS-MIB", "crpmsCpOverflowLimit"),
        ("CISCO-RPMS-MIB", "crpmsCpActiveCalls"),
        ("CISCO-RPMS-MIB", "crpmsCpActiveOverflowCalls"),
        ("CISCO-RPMS-MIB", "crpmsCpAttemptedCalls"),
        ("CISCO-RPMS-MIB", "crpmsCpAttemptedOverflowCalls"),
        ("CISCO-RPMS-MIB", "crpmsCpRejections"),
        ("CISCO-RPMS-MIB", "crpmsCpOverflowRejections"),
        ("CISCO-RPMS-MIB", "crpmsCpLimitThreshold"),
        ("CISCO-RPMS-MIB", "crpmsCpOverflowLimitThreshold"),
        ("CISCO-RPMS-MIB", "crpmsCpCallRejectionThreshold"),
        ("CISCO-RPMS-MIB", "crpmsCpOverflowRejectThreshold"),
        ("CISCO-RPMS-MIB", "crpmsCpEntryStatus"))
)
if mibBuilder.loadTexts:
    crpmsCpGroup.setStatus("current")
if mibBuilder.loadTexts:
    crpmsCpGroup.setDescription("This group contains a table providing the information of customer profile.")

crpmsVpdnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3, 2, 3)
)
crpmsVpdnGroup.setObjects(
      *(("CISCO-RPMS-MIB", "crpmsVpdnTunnelId"),
        ("CISCO-RPMS-MIB", "crpmsVpdnTunnelProtocol"),
        ("CISCO-RPMS-MIB", "crpmsVpdnLimit"),
        ("CISCO-RPMS-MIB", "crpmsVpdnOverflowLimit"),
        ("CISCO-RPMS-MIB", "crpmsVpdnMlpBundleLimit"),
        ("CISCO-RPMS-MIB", "crpmsVpdnLinksPerBundleLimit"),
        ("CISCO-RPMS-MIB", "crpmsVpdnBundles"),
        ("CISCO-RPMS-MIB", "crpmsVpdnActiveCalls"),
        ("CISCO-RPMS-MIB", "crpmsVpdnActiveOverflowCalls"),
        ("CISCO-RPMS-MIB", "crpmsVpdnRejections"),
        ("CISCO-RPMS-MIB", "crpmsVpdnSizeRejections"),
        ("CISCO-RPMS-MIB", "crpmsVpdnLimitThreshold"),
        ("CISCO-RPMS-MIB", "crpmsVpdnEntryStatus"),
        ("CISCO-RPMS-MIB", "crpmsVpdnGroupCpEntryStatus"))
)
if mibBuilder.loadTexts:
    crpmsVpdnGroup.setStatus("current")
if mibBuilder.loadTexts:
    crpmsVpdnGroup.setDescription("This group contains tables providing the information of VPDN.")

crpmsNotifGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3, 2, 4)
)
crpmsNotifGroup.setObjects(
      *(("CISCO-RPMS-MIB", "crpmsAlarmObject"),
        ("CISCO-RPMS-MIB", "crpmsAlarmValue"),
        ("CISCO-RPMS-MIB", "crpmsAlarmThresholdObject"))
)
if mibBuilder.loadTexts:
    crpmsNotifGroup.setStatus("current")
if mibBuilder.loadTexts:
    crpmsNotifGroup.setDescription("This group contains helper objects specifying notifications.")


# Notification objects

crpmsRisingAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 2, 0, 1)
)
crpmsRisingAlarm.setObjects(
      *(("CISCO-RPMS-MIB", "crpmsAlarmObject"),
        ("CISCO-RPMS-MIB", "crpmsAlarmValue"),
        ("CISCO-RPMS-MIB", "crpmsAlarmThresholdObject"))
)
if mibBuilder.loadTexts:
    crpmsRisingAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crpmsRisingAlarm.setDescription("This trap is generated to notify the manager(s) that one of the thresholds is crossed in rising direction (exceeded). The same trap will not be generated until the sample value falls below the threshold low water mark and rises to cross it again. NOTE: A threshold low water mark is by default 90% of the actual threshold percentage (threshold * 90%) integer rounded. ")

crpmsFallingAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 2, 0, 2)
)
crpmsFallingAlarm.setObjects(
      *(("CISCO-RPMS-MIB", "crpmsAlarmObject"),
        ("CISCO-RPMS-MIB", "crpmsAlarmValue"),
        ("CISCO-RPMS-MIB", "crpmsAlarmThresholdObject"))
)
if mibBuilder.loadTexts:
    crpmsFallingAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crpmsFallingAlarm.setDescription("This trap is generated to notify the manager(s) that one of the thresholds is crossed in the falling direction (reaches the threshold low water mark after being exceeded). The same trap will not be generated until the sample value rises above the threshold and reaches the low water mark again. NOTE: A threshold low water mark is by default 90% of the actual threshold percentage (threshold * 90%) integer rounded. ")


# Notifications groups

crpmsThresholdNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3, 2, 5)
)
crpmsThresholdNotifGroup.setObjects(
      *(("CISCO-RPMS-MIB", "crpmsRisingAlarm"),
        ("CISCO-RPMS-MIB", "crpmsFallingAlarm"))
)
if mibBuilder.loadTexts:
    crpmsThresholdNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crpmsThresholdNotifGroup.setDescription("This group contains threshold crossing related alarms and notifications.")


# Agent capabilities


# Module compliance

ciscoRpmsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 84, 3, 1, 1)
)
ciscoRpmsMIBCompliance.setObjects(
      *(("CISCO-RPMS-MIB", "crpmsSystemGroup"),
        ("CISCO-RPMS-MIB", "crpmsCpGroup"),
        ("CISCO-RPMS-MIB", "crpmsVpdnGroup"),
        ("CISCO-RPMS-MIB", "crpmsNotifGroup"),
        ("CISCO-RPMS-MIB", "crpmsThresholdNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoRpmsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRpmsMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco-RPMS-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RPMS-MIB",
    **{"ciscoRpmsMIB": ciscoRpmsMIB,
       "ciscoRpmsMIBObjects": ciscoRpmsMIBObjects,
       "crpmsSystem": crpmsSystem,
       "crpmsSubsystemTable": crpmsSubsystemTable,
       "crpmsSubsystemEntry": crpmsSubsystemEntry,
       "crpmsSubsystemIndex": crpmsSubsystemIndex,
       "crpmsSubsystemName": crpmsSubsystemName,
       "crpmsSubsystemUptime": crpmsSubsystemUptime,
       "crpmsCustomerProfile": crpmsCustomerProfile,
       "crpmsCpTable": crpmsCpTable,
       "crpmsCpEntry": crpmsCpEntry,
       "crpmsCpName": crpmsCpName,
       "crpmsCpLimit": crpmsCpLimit,
       "crpmsCpOverflowLimit": crpmsCpOverflowLimit,
       "crpmsCpActiveCalls": crpmsCpActiveCalls,
       "crpmsCpActiveOverflowCalls": crpmsCpActiveOverflowCalls,
       "crpmsCpAttemptedCalls": crpmsCpAttemptedCalls,
       "crpmsCpAttemptedOverflowCalls": crpmsCpAttemptedOverflowCalls,
       "crpmsCpRejections": crpmsCpRejections,
       "crpmsCpOverflowRejections": crpmsCpOverflowRejections,
       "crpmsCpLimitThreshold": crpmsCpLimitThreshold,
       "crpmsCpOverflowLimitThreshold": crpmsCpOverflowLimitThreshold,
       "crpmsCpCallRejectionThreshold": crpmsCpCallRejectionThreshold,
       "crpmsCpOverflowRejectThreshold": crpmsCpOverflowRejectThreshold,
       "crpmsCpEntryStatus": crpmsCpEntryStatus,
       "crpmsVpdn": crpmsVpdn,
       "crpmsVpdnGroupTable": crpmsVpdnGroupTable,
       "crpmsVpdnGroupEntry": crpmsVpdnGroupEntry,
       "crpmsVpdnGroupName": crpmsVpdnGroupName,
       "crpmsVpdnTunnelId": crpmsVpdnTunnelId,
       "crpmsVpdnTunnelProtocol": crpmsVpdnTunnelProtocol,
       "crpmsVpdnLimit": crpmsVpdnLimit,
       "crpmsVpdnOverflowLimit": crpmsVpdnOverflowLimit,
       "crpmsVpdnMlpBundleLimit": crpmsVpdnMlpBundleLimit,
       "crpmsVpdnLinksPerBundleLimit": crpmsVpdnLinksPerBundleLimit,
       "crpmsVpdnBundles": crpmsVpdnBundles,
       "crpmsVpdnActiveCalls": crpmsVpdnActiveCalls,
       "crpmsVpdnActiveOverflowCalls": crpmsVpdnActiveOverflowCalls,
       "crpmsVpdnRejections": crpmsVpdnRejections,
       "crpmsVpdnSizeRejections": crpmsVpdnSizeRejections,
       "crpmsVpdnLimitThreshold": crpmsVpdnLimitThreshold,
       "crpmsVpdnEntryStatus": crpmsVpdnEntryStatus,
       "crpmsVpdnGroupCpTable": crpmsVpdnGroupCpTable,
       "crpmsVpdnGroupCpEntry": crpmsVpdnGroupCpEntry,
       "crpmsVpdnGroupCpVpdnGroupName": crpmsVpdnGroupCpVpdnGroupName,
       "crpmsVpdnGroupCpCpName": crpmsVpdnGroupCpCpName,
       "crpmsVpdnGroupCpEntryStatus": crpmsVpdnGroupCpEntryStatus,
       "crpmsNotif": crpmsNotif,
       "crpmsAlarmObject": crpmsAlarmObject,
       "crpmsAlarmValue": crpmsAlarmValue,
       "crpmsAlarmThresholdObject": crpmsAlarmThresholdObject,
       "ciscoRpmsMIBNotificationPrefix": ciscoRpmsMIBNotificationPrefix,
       "ciscoRpmsMIBNotifications": ciscoRpmsMIBNotifications,
       "crpmsRisingAlarm": crpmsRisingAlarm,
       "crpmsFallingAlarm": crpmsFallingAlarm,
       "ciscoRpmsMIBConformance": ciscoRpmsMIBConformance,
       "ciscoRpmsMIBCompliances": ciscoRpmsMIBCompliances,
       "ciscoRpmsMIBCompliance": ciscoRpmsMIBCompliance,
       "ciscoRpmsMIBGroups": ciscoRpmsMIBGroups,
       "crpmsSystemGroup": crpmsSystemGroup,
       "crpmsCpGroup": crpmsCpGroup,
       "crpmsVpdnGroup": crpmsVpdnGroup,
       "crpmsNotifGroup": crpmsNotifGroup,
       "crpmsThresholdNotifGroup": crpmsThresholdNotifGroup}
)
