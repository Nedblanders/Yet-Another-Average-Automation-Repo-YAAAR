# SNMP MIB module (CISCO-C8500-REDUNDANCY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-C8500-REDUNDANCY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:36 2026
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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoC8500RedundancyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105)
)
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIB.setRevisions(
        ("2003-05-04 00:00",
         "1998-06-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIB.setLastUpdated("200305040000Z")
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIB.setDescription("This MIB allows management of redundancy of CPU and switch cards for the Catalyst 8540 switch, and other products with similar implementations. The Catalyst 8540 is an ATM switch. It has 13 (or, in some models, 14) slots, of which 2 slots can hold CPU cards, and 3 (or, in some models, 4) slots can hold switch cards. A switch card is one that contains the ATM switching fabric. Two switch cards are combined to operate in 20Gbps switching mode. For CPU cards, 1+1 redundancy is supported. For switch cards, 2+1 redundancy is supported.")


# Types definitions


# TEXTUAL-CONVENTIONS



class RedundancyStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notPresent", 1),
          ("ok", 2),
          ("fault", 3))
    )

    if mibBuilder.loadTexts:
        description = "The operational status of a card."


class RedundancyMode(TextualConvention, Integer32):
    status = "current"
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
        *(("active", 1),
          ("standby", 2),
          ("unused", 3),
          ("notPresent", 4))
    )

    if mibBuilder.loadTexts:
        description = "The redundancy mode of a card. The redundancy mode of a card is part of the state of the redundancy machine (i.e., the hardware or software that implements redundancy). The redundancy modes of all the cards in a redundancy group together represent the state of the redundancy machine for that redundancy group. The inputs to the redundancy machine that cause the redundancy mode of a card to transition from one value to another are events like card failure, card removal, user configuration, etc. Objects defined using this TC have a MAX-ACCESS of read-write or read-create. This allows a user to force the redundancy machine to transition to a desired state. The following values may be written: active(1) - Make this card an active member of the redundancy group. standby(2) - Make this card a standby member of the redundancy group. unused(3) - Do not use this card. Writing the above values may cause a switchover. When read, the values mean: active(1) - This card is an active member of the redundancy group. standby(2) - This card is a standby member of the redundancy group. unused(3) - This card is not being used at present. notPresent(4) - There is no card in the slot. "


class RedundancySlotIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "A value that identifies a physical slot in the chassis. For a chassis with slots that are numbered left to right, the leftmost slot has value 1. For a chassis with slots that are numbered top to bottom, the topmost slot has value 1."


# MIB Managed Objects in the order of their OIDs

_CiscoC8500RedundancyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoC8500RedundancyMIBObjects = _CiscoC8500RedundancyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1)
)
_CcrCpu_ObjectIdentity = ObjectIdentity
ccrCpu = _CcrCpu_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1)
)
_CcrCpuTable_Object = MibTable
ccrCpuTable = _CcrCpuTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ccrCpuTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrCpuTable.setDescription("There is an entry in this table for each slot that can hold a CPU card.")
_CcrCpuEntry_Object = MibTableRow
ccrCpuEntry = _CcrCpuEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 1, 1)
)
ccrCpuEntry.setIndexNames(
    (0, "CISCO-C8500-REDUNDANCY-MIB", "ccrCpuSlotIndex"),
)
if mibBuilder.loadTexts:
    ccrCpuEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrCpuEntry.setDescription("Redundancy information for a CPU card.")
_CcrCpuSlotIndex_Type = RedundancySlotIndex
_CcrCpuSlotIndex_Object = MibTableColumn
ccrCpuSlotIndex = _CcrCpuSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 1, 1, 1),
    _CcrCpuSlotIndex_Type()
)
ccrCpuSlotIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrCpuSlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccrCpuSlotIndex.setDescription("Identifies a chassis slot.")
_CcrCpuMode_Type = RedundancyMode
_CcrCpuMode_Object = MibTableColumn
ccrCpuMode = _CcrCpuMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 1, 1, 2),
    _CcrCpuMode_Type()
)
ccrCpuMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrCpuMode.setStatus("current")
if mibBuilder.loadTexts:
    ccrCpuMode.setDescription("The redundancy mode of this CPU card.")
_CcrCpuStatus_Type = RedundancyStatus
_CcrCpuStatus_Object = MibTableColumn
ccrCpuStatus = _CcrCpuStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 1, 1, 3),
    _CcrCpuStatus_Type()
)
ccrCpuStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrCpuStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrCpuStatus.setDescription("The operational status of this CPU card.")


class _CcrSyncConfigOnSet_Type(Bits):
    """Custom type ccrSyncConfigOnSet based on Bits"""
    namedValues = NamedValues(
        *(("runningConfig", 0),
          ("startupConfig", 1))
    )

_CcrSyncConfigOnSet_Type.__name__ = "Bits"
_CcrSyncConfigOnSet_Object = MibScalar
ccrSyncConfigOnSet = _CcrSyncConfigOnSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 2),
    _CcrSyncConfigOnSet_Type()
)
ccrSyncConfigOnSet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrSyncConfigOnSet.setStatus("current")
if mibBuilder.loadTexts:
    ccrSyncConfigOnSet.setDescription("The device's running-configuration and startup-configuration both reside on the active CPU card. This object indicates whether these configurations should be copied from the active CPU to the standby CPU whenever they change. It is acceptable to copy either, both, or neither.")


class _CcrCpuStandbyEnableMode_Type(TruthValue):
    """Custom type ccrCpuStandbyEnableMode based on TruthValue"""
    defaultValue = 2


_CcrCpuStandbyEnableMode_Type.__name__ = "TruthValue"
_CcrCpuStandbyEnableMode_Object = MibScalar
ccrCpuStandbyEnableMode = _CcrCpuStandbyEnableMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 3),
    _CcrCpuStandbyEnableMode_Type()
)
ccrCpuStandbyEnableMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrCpuStandbyEnableMode.setStatus("current")
if mibBuilder.loadTexts:
    ccrCpuStandbyEnableMode.setDescription("This object is used to allow or disallow the execution of the enable exec command on the secondary CPU. When set to 'true', the enable exec command can be executed on secondary CPU, and the user may enter enable mode after keying in the password configured. When set to 'false', the enable exec command cannot be executed; thus, no user may enter enabled mode.")


class _CcrCpuSwitchoverTime_Type(Integer32):
    """Custom type ccrCpuSwitchoverTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcrCpuSwitchoverTime_Type.__name__ = "Integer32"
_CcrCpuSwitchoverTime_Object = MibScalar
ccrCpuSwitchoverTime = _CcrCpuSwitchoverTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 4),
    _CcrCpuSwitchoverTime_Type()
)
ccrCpuSwitchoverTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrCpuSwitchoverTime.setStatus("current")
if mibBuilder.loadTexts:
    ccrCpuSwitchoverTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ccrCpuSwitchoverTime.setDescription("The time taken for the most recent CPU switchover.")


class _CcrForceCounterSync_Type(Integer32):
    """Custom type ccrForceCounterSync based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("forcesync", 1),
          ("noop", 2))
    )


_CcrForceCounterSync_Type.__name__ = "Integer32"
_CcrForceCounterSync_Object = MibScalar
ccrForceCounterSync = _CcrForceCounterSync_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 5),
    _CcrForceCounterSync_Type()
)
ccrForceCounterSync.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrForceCounterSync.setStatus("current")
if mibBuilder.loadTexts:
    ccrForceCounterSync.setDescription("This object is used to force the synchronization of counters from primary CPU to secondary CPU. It should generally be set just before a controlled Route Processor Switchover. When this object is retrieved, the value 'noop' is returned. When this object is set to 'noop' no operation is performed.")


class _CcrIfCounterSyncFreq_Type(Integer32):
    """Custom type ccrIfCounterSyncFreq based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CcrIfCounterSyncFreq_Type.__name__ = "Integer32"
_CcrIfCounterSyncFreq_Object = MibScalar
ccrIfCounterSyncFreq = _CcrIfCounterSyncFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 6),
    _CcrIfCounterSyncFreq_Type()
)
ccrIfCounterSyncFreq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrIfCounterSyncFreq.setStatus("current")
if mibBuilder.loadTexts:
    ccrIfCounterSyncFreq.setUnits("minutes")
if mibBuilder.loadTexts:
    ccrIfCounterSyncFreq.setDescription("This object configures the periodicity of interface counter synchronization from primary CPU to secondary CPU. Setting this object to 0 will disable counter synchronization.")


class _CcrVcCounterSyncFreq_Type(Integer32):
    """Custom type ccrVcCounterSyncFreq based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CcrVcCounterSyncFreq_Type.__name__ = "Integer32"
_CcrVcCounterSyncFreq_Object = MibScalar
ccrVcCounterSyncFreq = _CcrVcCounterSyncFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 7),
    _CcrVcCounterSyncFreq_Type()
)
ccrVcCounterSyncFreq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrVcCounterSyncFreq.setStatus("current")
if mibBuilder.loadTexts:
    ccrVcCounterSyncFreq.setUnits("minutes")
if mibBuilder.loadTexts:
    ccrVcCounterSyncFreq.setDescription("This object configures the periodicity of Virtual Circuit (VC) counter synchronization from primary CPU to secondary CPU. Setting this object to 0 will disable counter synchronization.")
_CcrSigCounterSyncEnable_Type = TruthValue
_CcrSigCounterSyncEnable_Object = MibScalar
ccrSigCounterSyncEnable = _CcrSigCounterSyncEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 1, 8),
    _CcrSigCounterSyncEnable_Type()
)
ccrSigCounterSyncEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrSigCounterSyncEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccrSigCounterSyncEnable.setDescription("This object configures the synchronization of ATM Signalling Statistics from primary CPU to secondary CPU. When this object is set to 'true', sychronization is enabled. When this object is set to 'false', synchronization is disabled.")
_CcrSwitch_ObjectIdentity = ObjectIdentity
ccrSwitch = _CcrSwitch_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2)
)
_CcrSwitchTable_Object = MibTable
ccrSwitchTable = _CcrSwitchTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccrSwitchTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchTable.setDescription("There is an entry in this table for each slot that can hold a switch card. A 'switch card' is a card that contains the ATM switch fabric.")
_CcrSwitchEntry_Object = MibTableRow
ccrSwitchEntry = _CcrSwitchEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 1, 1)
)
ccrSwitchEntry.setIndexNames(
    (0, "CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchSlotIndex"),
)
if mibBuilder.loadTexts:
    ccrSwitchEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchEntry.setDescription("Redundancy information for a switch card.")
_CcrSwitchSlotIndex_Type = RedundancySlotIndex
_CcrSwitchSlotIndex_Object = MibTableColumn
ccrSwitchSlotIndex = _CcrSwitchSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 1, 1, 1),
    _CcrSwitchSlotIndex_Type()
)
ccrSwitchSlotIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrSwitchSlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchSlotIndex.setDescription("Identifies a chassis slot.")
_CcrSwitchMode_Type = RedundancyMode
_CcrSwitchMode_Object = MibTableColumn
ccrSwitchMode = _CcrSwitchMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 1, 1, 2),
    _CcrSwitchMode_Type()
)
ccrSwitchMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrSwitchMode.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchMode.setDescription("The redundancy mode of this switch card.")
_CcrSwitchStatus_Type = RedundancyStatus
_CcrSwitchStatus_Object = MibTableColumn
ccrSwitchStatus = _CcrSwitchStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 1, 1, 3),
    _CcrSwitchStatus_Type()
)
ccrSwitchStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrSwitchStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchStatus.setDescription("The operational status of this switch card.")
_CcrSwitchLastSwitchoverTime_Type = TimeStamp
_CcrSwitchLastSwitchoverTime_Object = MibScalar
ccrSwitchLastSwitchoverTime = _CcrSwitchLastSwitchoverTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 2),
    _CcrSwitchLastSwitchoverTime_Type()
)
ccrSwitchLastSwitchoverTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrSwitchLastSwitchoverTime.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchLastSwitchoverTime.setDescription("The value of sysUpTime at the last switchover of the switch cards. The value is zero if there was no switchover since agent initialization.")


class _CcrSwitchLastSwitchoverReason_Type(Integer32):
    """Custom type ccrSwitchLastSwitchoverReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("notKnown", 2),
          ("userInitiated", 3),
          ("cardFailed", 4),
          ("cardRecovered", 5),
          ("cardRemoved", 6),
          ("cardInserted", 7))
    )


_CcrSwitchLastSwitchoverReason_Type.__name__ = "Integer32"
_CcrSwitchLastSwitchoverReason_Object = MibScalar
ccrSwitchLastSwitchoverReason = _CcrSwitchLastSwitchoverReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 3),
    _CcrSwitchLastSwitchoverReason_Type()
)
ccrSwitchLastSwitchoverReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrSwitchLastSwitchoverReason.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchLastSwitchoverReason.setDescription("The reason for the last switch card switchover. The value is none(1) if there was no switchover since agent initialization.")


class _CcrSwitchBw_Type(Integer32):
    """Custom type ccrSwitchBw based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("tenGbps", 1),
          ("twentyGbps", 2))
    )


_CcrSwitchBw_Type.__name__ = "Integer32"
_CcrSwitchBw_Object = MibScalar
ccrSwitchBw = _CcrSwitchBw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 4),
    _CcrSwitchBw_Type()
)
ccrSwitchBw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrSwitchBw.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchBw.setDescription("The switching capacity (i.e., bandwidth) of the switch fabric. tenGbps(1) - 10 Gigabits/sec twentyGbps(2) - 20 Gigabits/sec. ")


class _CcrDesiredSwitchBw_Type(Integer32):
    """Custom type ccrDesiredSwitchBw based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("tenGbps", 1),
          ("twentyGbps", 2))
    )


_CcrDesiredSwitchBw_Type.__name__ = "Integer32"
_CcrDesiredSwitchBw_Object = MibScalar
ccrDesiredSwitchBw = _CcrDesiredSwitchBw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 1, 2, 5),
    _CcrDesiredSwitchBw_Type()
)
ccrDesiredSwitchBw.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrDesiredSwitchBw.setStatus("current")
if mibBuilder.loadTexts:
    ccrDesiredSwitchBw.setDescription("The desired switching capacity (i.e., bandwidth) of the switch fabric. tenGbps(1) - 10 Gigabits/sec twentyGbps(2) - 20 Gigabits/sec If the value configured by writing to this object is supported by the device, it will be applied at the next reboot. The speed at which the switch fabric is currently operating is reflected by the value of ccrSwitchBw.")
_CiscoC8500RedundancyMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoC8500RedundancyMIBNotificationPrefix = _CiscoC8500RedundancyMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 2)
)
_CcrMIBNotifications_ObjectIdentity = ObjectIdentity
ccrMIBNotifications = _CcrMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 2, 0)
)
_CiscoC8500RedundancyMIBConformance_ObjectIdentity = ObjectIdentity
ciscoC8500RedundancyMIBConformance = _CiscoC8500RedundancyMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3)
)
_CiscoC8500RedundancyMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoC8500RedundancyMIBCompliances = _CiscoC8500RedundancyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3, 1)
)
_CiscoC8500RedundancyMIBGroups_ObjectIdentity = ObjectIdentity
ciscoC8500RedundancyMIBGroups = _CiscoC8500RedundancyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3, 2)
)

# Managed Objects groups

ccrCpuMibGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3, 2, 1)
)
ccrCpuMibGroup.setObjects(
      *(("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuMode"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuStatus"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSyncConfigOnSet"))
)
if mibBuilder.loadTexts:
    ccrCpuMibGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccrCpuMibGroup.setDescription("A collection of objects providing the ability to manage CPU card redundancy.")

ccrSwitchMibGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3, 2, 2)
)
ccrSwitchMibGroup.setObjects(
      *(("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchMode"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchStatus"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchLastSwitchoverTime"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchLastSwitchoverReason"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchBw"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrDesiredSwitchBw"))
)
if mibBuilder.loadTexts:
    ccrSwitchMibGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrSwitchMibGroup.setDescription("A collection of objects providing the ability to manage Switch Fabric card redundancy.")

ccrCpuMibGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3, 2, 4)
)
ccrCpuMibGroup1.setObjects(
      *(("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuMode"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuStatus"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSyncConfigOnSet"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuStandbyEnableMode"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuSwitchoverTime"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrForceCounterSync"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrIfCounterSyncFreq"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrVcCounterSyncFreq"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSigCounterSyncEnable"))
)
if mibBuilder.loadTexts:
    ccrCpuMibGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ccrCpuMibGroup1.setDescription("A collection of objects providing the ability to manage CPU card redundancy and redundancy feature for counter, enable password on secondary and switchover duration.")


# Notification objects

ccrCpuStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 2, 0, 1)
)
ccrCpuStatusChange.setObjects(
    ("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuStatus")
)
if mibBuilder.loadTexts:
    ccrCpuStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccrCpuStatusChange.setDescription("This notification is generated when the value of ccrCpuStatus changes for a CPU card. The varbind indicates the current status of the affected card.")

ccrSwitchStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 2, 0, 2)
)
ccrSwitchStatusChange.setObjects(
    ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchStatus")
)
if mibBuilder.loadTexts:
    ccrSwitchStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccrSwitchStatusChange.setDescription("This notification is generated when the value of ccrSwitchStatus changes for a switch card. The varbind indicates the current status of the affected card.")

ccrSwitchModeChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 2, 0, 3)
)
ccrSwitchModeChange.setObjects(
    ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchMode")
)
if mibBuilder.loadTexts:
    ccrSwitchModeChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccrSwitchModeChange.setDescription("This notification is generated when the value of ccrSwitchMode changes from active(1) to either standby(2) or unused(3) or notPresent(4). The varbind indicates the current mode of the affected card.")


# Notifications groups

ccrNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3, 2, 3)
)
ccrNotificationsGroup.setObjects(
      *(("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuStatusChange"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchStatusChange"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchModeChange"))
)
if mibBuilder.loadTexts:
    ccrNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccrNotificationsGroup.setDescription("A collection of notifications related to redundancy.")


# Agent capabilities


# Module compliance

ciscoC8500RedundancyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3, 1, 1)
)
ciscoC8500RedundancyMIBCompliance.setObjects(
      *(("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuMibGroup"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchMibGroup"))
)
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIBCompliance.setDescription("The compliance statement for Cisco agents which implement the CISCO-C8500-REDUNDANCY-MIB.")

ciscoC8500RedundancyMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 105, 3, 1, 2)
)
ciscoC8500RedundancyMIBComplianceRev1.setObjects(
      *(("CISCO-C8500-REDUNDANCY-MIB", "ccrCpuMibGroup1"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrSwitchMibGroup"),
        ("CISCO-C8500-REDUNDANCY-MIB", "ccrNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoC8500RedundancyMIBComplianceRev1.setDescription("The compliance statement to include objects related to the redundancy features like enable password on secondary, switchover duration and counter.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-C8500-REDUNDANCY-MIB",
    **{"RedundancyStatus": RedundancyStatus,
       "RedundancyMode": RedundancyMode,
       "RedundancySlotIndex": RedundancySlotIndex,
       "ciscoC8500RedundancyMIB": ciscoC8500RedundancyMIB,
       "ciscoC8500RedundancyMIBObjects": ciscoC8500RedundancyMIBObjects,
       "ccrCpu": ccrCpu,
       "ccrCpuTable": ccrCpuTable,
       "ccrCpuEntry": ccrCpuEntry,
       "ccrCpuSlotIndex": ccrCpuSlotIndex,
       "ccrCpuMode": ccrCpuMode,
       "ccrCpuStatus": ccrCpuStatus,
       "ccrSyncConfigOnSet": ccrSyncConfigOnSet,
       "ccrCpuStandbyEnableMode": ccrCpuStandbyEnableMode,
       "ccrCpuSwitchoverTime": ccrCpuSwitchoverTime,
       "ccrForceCounterSync": ccrForceCounterSync,
       "ccrIfCounterSyncFreq": ccrIfCounterSyncFreq,
       "ccrVcCounterSyncFreq": ccrVcCounterSyncFreq,
       "ccrSigCounterSyncEnable": ccrSigCounterSyncEnable,
       "ccrSwitch": ccrSwitch,
       "ccrSwitchTable": ccrSwitchTable,
       "ccrSwitchEntry": ccrSwitchEntry,
       "ccrSwitchSlotIndex": ccrSwitchSlotIndex,
       "ccrSwitchMode": ccrSwitchMode,
       "ccrSwitchStatus": ccrSwitchStatus,
       "ccrSwitchLastSwitchoverTime": ccrSwitchLastSwitchoverTime,
       "ccrSwitchLastSwitchoverReason": ccrSwitchLastSwitchoverReason,
       "ccrSwitchBw": ccrSwitchBw,
       "ccrDesiredSwitchBw": ccrDesiredSwitchBw,
       "ciscoC8500RedundancyMIBNotificationPrefix": ciscoC8500RedundancyMIBNotificationPrefix,
       "ccrMIBNotifications": ccrMIBNotifications,
       "ccrCpuStatusChange": ccrCpuStatusChange,
       "ccrSwitchStatusChange": ccrSwitchStatusChange,
       "ccrSwitchModeChange": ccrSwitchModeChange,
       "ciscoC8500RedundancyMIBConformance": ciscoC8500RedundancyMIBConformance,
       "ciscoC8500RedundancyMIBCompliances": ciscoC8500RedundancyMIBCompliances,
       "ciscoC8500RedundancyMIBCompliance": ciscoC8500RedundancyMIBCompliance,
       "ciscoC8500RedundancyMIBComplianceRev1": ciscoC8500RedundancyMIBComplianceRev1,
       "ciscoC8500RedundancyMIBGroups": ciscoC8500RedundancyMIBGroups,
       "ccrCpuMibGroup": ccrCpuMibGroup,
       "ccrSwitchMibGroup": ccrSwitchMibGroup,
       "ccrNotificationsGroup": ccrNotificationsGroup,
       "ccrCpuMibGroup1": ccrCpuMibGroup1}
)
