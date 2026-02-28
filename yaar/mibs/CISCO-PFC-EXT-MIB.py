# SNMP MIB module (CISCO-PFC-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PFC-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:02 2026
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

(QosQueueNumber,) = mibBuilder.importSymbols(
    "CISCO-QOS-TC-MIB",
    "QosQueueNumber")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(Unsigned64,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Unsigned64")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoPfcExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 813)
)
if mibBuilder.loadTexts:
    ciscoPfcExtMIB.setRevisions(
        ("2017-05-26 00:00",
         "2016-11-30 00:00",
         "2016-04-28 00:00",
         "2013-09-26 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPfcExtMIB.setLastUpdated("201705260000Z")
if mibBuilder.loadTexts:
    ciscoPfcExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPfcExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPfcExtMIB.setDescription("This MIB module defines management objects for monitoring information of Priority-based Flow Control. Deprecated ciscoPfcExtMIBCompliance2, which is replaced by ciscoPfcExtMIBCompliance3. The following terms are used throughout the MIB: PFC: Priority Flow Control")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoPfcExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoPfcExtMIBNotifs = _CiscoPfcExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 0)
)
_CiscoPfcExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPfcExtMIBObjects = _CiscoPfcExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1)
)
_CpfcIfTable_Object = MibTable
cpfcIfTable = _CpfcIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 1)
)
if mibBuilder.loadTexts:
    cpfcIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfTable.setDescription("A list of PFC informaton for each interface in the system capable of providing such information.")
_CpfcIfEntry_Object = MibTableRow
cpfcIfEntry = _CpfcIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 1, 1)
)
cpfcIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cpfcIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfEntry.setReference("802.1Qbb clause 12.18")
if mibBuilder.loadTexts:
    cpfcIfEntry.setDescription("Each entry contains the PFC statistics information of the interface.")
_CpfcIfRequests_Type = Counter64
_CpfcIfRequests_Object = MibTableColumn
cpfcIfRequests = _CpfcIfRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 1, 1, 1),
    _CpfcIfRequests_Type()
)
cpfcIfRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcIfRequests.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfRequests.setDescription("A count of the invoked PFC M_CONTROL.request primitives for a particular interface.")
_CpfcIfIndications_Type = Counter64
_CpfcIfIndications_Object = MibTableColumn
cpfcIfIndications = _CpfcIfIndications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 1, 1, 2),
    _CpfcIfIndications_Type()
)
cpfcIfIndications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcIfIndications.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfIndications.setDescription("A count of the received PFC M_CONTROL.indication primitives for a particular interface.")
_CpfcIfPriorityTable_Object = MibTable
cpfcIfPriorityTable = _CpfcIfPriorityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 2)
)
if mibBuilder.loadTexts:
    cpfcIfPriorityTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityTable.setDescription("A list of PFC informaton for each PFC priority of each interface in the system capable of providing such information.")
_CpfcIfPriorityEntry_Object = MibTableRow
cpfcIfPriorityEntry = _CpfcIfPriorityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 2, 1)
)
cpfcIfPriorityEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PFC-EXT-MIB", "cpfcIfPriorityValue"),
)
if mibBuilder.loadTexts:
    cpfcIfPriorityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityEntry.setDescription("Each entry contains the PFC statistics information for a PFC priority of the interface.")


class _CpfcIfPriorityValue_Type(Integer32):
    """Custom type cpfcIfPriorityValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CpfcIfPriorityValue_Type.__name__ = "Integer32"
_CpfcIfPriorityValue_Object = MibTableColumn
cpfcIfPriorityValue = _CpfcIfPriorityValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 2, 1, 1),
    _CpfcIfPriorityValue_Type()
)
cpfcIfPriorityValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfcIfPriorityValue.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityValue.setDescription("This object indicates the priority value of the PFC capable interface.")
_CpfcIfPriorityRequests_Type = Counter64
_CpfcIfPriorityRequests_Object = MibTableColumn
cpfcIfPriorityRequests = _CpfcIfPriorityRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 2, 1, 2),
    _CpfcIfPriorityRequests_Type()
)
cpfcIfPriorityRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcIfPriorityRequests.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityRequests.setDescription("A count of invoked request premitives for a specific PFC priority of a particular interface.")
_CpfcIfPriorityIndications_Type = Counter64
_CpfcIfPriorityIndications_Object = MibTableColumn
cpfcIfPriorityIndications = _CpfcIfPriorityIndications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 2, 1, 3),
    _CpfcIfPriorityIndications_Type()
)
cpfcIfPriorityIndications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcIfPriorityIndications.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityIndications.setDescription("A count of the received indication primitives for a specific PFC priority of a particular interface.")
_CpfcWatchdogIfQueueInfoTable_Object = MibTable
cpfcWatchdogIfQueueInfoTable = _CpfcWatchdogIfQueueInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3)
)
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueInfoTable.setDescription("This table provides PFC Watchdog Timer related information for each queue of each watchdog timer capable interface.")
_CpfcWatchdogIfQueueInfoEntry_Object = MibTableRow
cpfcWatchdogIfQueueInfoEntry = _CpfcWatchdogIfQueueInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1)
)
cpfcWatchdogIfQueueInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PFC-EXT-MIB", "cpfcWatchdogIfQueueNumber"),
)
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueInfoEntry.setDescription("Each entry contains the PFC Watchdog Time information, which are per interface and per queue.")
_CpfcWatchdogIfQueueNumber_Type = QosQueueNumber
_CpfcWatchdogIfQueueNumber_Object = MibTableColumn
cpfcWatchdogIfQueueNumber = _CpfcWatchdogIfQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1, 1),
    _CpfcWatchdogIfQueueNumber_Type()
)
cpfcWatchdogIfQueueNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueNumber.setDescription("This object indicates the queue number of the interface.")


class _CpfcWatchdogIfQueueState_Type(Integer32):
    """Custom type cpfcWatchdogIfQueueState based on Integer32"""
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
          ("shutdown", 2),
          ("notApplicable", 3))
    )


_CpfcWatchdogIfQueueState_Type.__name__ = "Integer32"
_CpfcWatchdogIfQueueState_Object = MibTableColumn
cpfcWatchdogIfQueueState = _CpfcWatchdogIfQueueState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1, 2),
    _CpfcWatchdogIfQueueState_Type()
)
cpfcWatchdogIfQueueState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueState.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueState.setDescription("This object indicates the state of the PFC queue for the interface.")
_CpfcWatchdogIfQueueShutdowns_Type = Counter64
_CpfcWatchdogIfQueueShutdowns_Object = MibTableColumn
cpfcWatchdogIfQueueShutdowns = _CpfcWatchdogIfQueueShutdowns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1, 3),
    _CpfcWatchdogIfQueueShutdowns_Type()
)
cpfcWatchdogIfQueueShutdowns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueShutdowns.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueShutdowns.setDescription("This object indicates the number of times a given PFC queue was shutdown for the interface.")
_CpfcWatchdogIfQueueRestores_Type = Counter64
_CpfcWatchdogIfQueueRestores_Object = MibTableColumn
cpfcWatchdogIfQueueRestores = _CpfcWatchdogIfQueueRestores_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1, 4),
    _CpfcWatchdogIfQueueRestores_Type()
)
cpfcWatchdogIfQueueRestores.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueRestores.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueRestores.setDescription("This object indicates the number of times a given Priority Flow Control queue was restored for the interface.")
_CpfcWatchdogIfQueueTotalDropPkts_Type = Counter64
_CpfcWatchdogIfQueueTotalDropPkts_Object = MibTableColumn
cpfcWatchdogIfQueueTotalDropPkts = _CpfcWatchdogIfQueueTotalDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1, 5),
    _CpfcWatchdogIfQueueTotalDropPkts_Type()
)
cpfcWatchdogIfQueueTotalDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueTotalDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueTotalDropPkts.setDescription("This object indicates total number of packets that were dropped due to corrective action for a given PFC queue of the interface.")
_CpfcWatchdogIfQueueDropPkts_Type = CounterBasedGauge64
_CpfcWatchdogIfQueueDropPkts_Object = MibTableColumn
cpfcWatchdogIfQueueDropPkts = _CpfcWatchdogIfQueueDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1, 6),
    _CpfcWatchdogIfQueueDropPkts_Type()
)
cpfcWatchdogIfQueueDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueDropPkts.setDescription("This object indicates total number of packets that have been dropped due to corrective action since last shutdown action for a given PFC queue of the interface.")
_CpfcWatchdogIfQueueDropInPkts_Type = CounterBasedGauge64
_CpfcWatchdogIfQueueDropInPkts_Object = MibTableColumn
cpfcWatchdogIfQueueDropInPkts = _CpfcWatchdogIfQueueDropInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1, 7),
    _CpfcWatchdogIfQueueDropInPkts_Type()
)
cpfcWatchdogIfQueueDropInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueDropInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueDropInPkts.setDescription("This object indicates total number of ingress packets that have been dropped due to corrective action since last shutdown action for a given PFC queue of the interface.")
_CpfcWatchdogIfQueueTotalDropInPkts_Type = CounterBasedGauge64
_CpfcWatchdogIfQueueTotalDropInPkts_Object = MibTableColumn
cpfcWatchdogIfQueueTotalDropInPkts = _CpfcWatchdogIfQueueTotalDropInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 3, 1, 8),
    _CpfcWatchdogIfQueueTotalDropInPkts_Type()
)
cpfcWatchdogIfQueueTotalDropInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueTotalDropInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cpfcWatchdogIfQueueTotalDropInPkts.setDescription("This object indicates total number of ingress packets that have been dropped due to corrective action for a given PFC queue of the interface.")
_CpfcIfPriorityWaitTable_Object = MibTable
cpfcIfPriorityWaitTable = _CpfcIfPriorityWaitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 4)
)
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitTable.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitTable.setDescription("A collection of objects that provides the time value of the CoS which are paused for each interface.")
_CpfcIfPriorityWaitEntry_Object = MibTableRow
cpfcIfPriorityWaitEntry = _CpfcIfPriorityWaitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 4, 1)
)
cpfcIfPriorityWaitEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-PFC-EXT-MIB", "cpfcIfPriorityWaitCoS"),
)
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitEntry.setDescription("Each entry contains the PFC pause time information of each interface per CoS value.")


class _CpfcIfPriorityWaitCoS_Type(Integer32):
    """Custom type cpfcIfPriorityWaitCoS based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CpfcIfPriorityWaitCoS_Type.__name__ = "Integer32"
_CpfcIfPriorityWaitCoS_Object = MibTableColumn
cpfcIfPriorityWaitCoS = _CpfcIfPriorityWaitCoS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 4, 1, 1),
    _CpfcIfPriorityWaitCoS_Type()
)
cpfcIfPriorityWaitCoS.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitCoS.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitCoS.setDescription("This object indicates the priority value of the PFC capable interface.")
_CpfcIfPriorityWaitRx_Type = Unsigned64
_CpfcIfPriorityWaitRx_Object = MibTableColumn
cpfcIfPriorityWaitRx = _CpfcIfPriorityWaitRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 4, 1, 2),
    _CpfcIfPriorityWaitRx_Type()
)
cpfcIfPriorityWaitRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitRx.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitRx.setUnits("micro-seconds")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitRx.setDescription("This object indicates the time in microseconds for which a link is not transmitting data which indicates the port is in conitnuous pause receiving state.")
_CpfcIfPriorityWaitTx_Type = Unsigned64
_CpfcIfPriorityWaitTx_Object = MibTableColumn
cpfcIfPriorityWaitTx = _CpfcIfPriorityWaitTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 1, 4, 1, 3),
    _CpfcIfPriorityWaitTx_Type()
)
cpfcIfPriorityWaitTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitTx.setStatus("current")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitTx.setUnits("micro-seconds")
if mibBuilder.loadTexts:
    cpfcIfPriorityWaitTx.setDescription("This object indicates the time in microseconds for which a link is not receiving data which indicates the port is in continuous pause transmitting state.")
_CiscoPfcExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoPfcExtMIBConform = _CiscoPfcExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2)
)
_CiscoPfcExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPfcExtMIBCompliances = _CiscoPfcExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 1)
)
_CiscoPfcExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPfcExtMIBGroups = _CiscoPfcExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 2)
)

# Managed Objects groups

ciscoPfcExtIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 2, 1)
)
ciscoPfcExtIfGroup.setObjects(
      *(("CISCO-PFC-EXT-MIB", "cpfcIfRequests"),
        ("CISCO-PFC-EXT-MIB", "cpfcIfIndications"))
)
if mibBuilder.loadTexts:
    ciscoPfcExtIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPfcExtIfGroup.setDescription("A collection of objects that provides PFC information of each interface capable of providing such information.")

ciscoPfcExtIfPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 2, 2)
)
ciscoPfcExtIfPriorityGroup.setObjects(
      *(("CISCO-PFC-EXT-MIB", "cpfcIfPriorityRequests"),
        ("CISCO-PFC-EXT-MIB", "cpfcIfPriorityIndications"))
)
if mibBuilder.loadTexts:
    ciscoPfcExtIfPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPfcExtIfPriorityGroup.setDescription("A collection of objects that provides PFC information of each PFC priority of an interface capable of providing such information.")

ciscoPfcExtWatchdogIfQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 2, 3)
)
ciscoPfcExtWatchdogIfQueueGroup.setObjects(
      *(("CISCO-PFC-EXT-MIB", "cpfcWatchdogIfQueueState"),
        ("CISCO-PFC-EXT-MIB", "cpfcWatchdogIfQueueShutdowns"),
        ("CISCO-PFC-EXT-MIB", "cpfcWatchdogIfQueueRestores"),
        ("CISCO-PFC-EXT-MIB", "cpfcWatchdogIfQueueTotalDropPkts"),
        ("CISCO-PFC-EXT-MIB", "cpfcWatchdogIfQueueDropPkts"))
)
if mibBuilder.loadTexts:
    ciscoPfcExtWatchdogIfQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPfcExtWatchdogIfQueueGroup.setDescription("A collection of object(s) for PFC watchdog timer information of each queue of an interface capable of providing such information.")

ciscoPfcExtWatchdogIfQueueDropInPktGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 2, 4)
)
ciscoPfcExtWatchdogIfQueueDropInPktGroup.setObjects(
      *(("CISCO-PFC-EXT-MIB", "cpfcWatchdogIfQueueDropInPkts"),
        ("CISCO-PFC-EXT-MIB", "cpfcWatchdogIfQueueTotalDropInPkts"))
)
if mibBuilder.loadTexts:
    ciscoPfcExtWatchdogIfQueueDropInPktGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPfcExtWatchdogIfQueueDropInPktGroup.setDescription("A collection of object(s) for PFC watchdog Ingress Drop packets of each queue of an interface capable of providing such information.")

ciscoPfcExtIfPriorityWaitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 2, 5)
)
ciscoPfcExtIfPriorityWaitGroup.setObjects(
      *(("CISCO-PFC-EXT-MIB", "cpfcIfPriorityWaitRx"),
        ("CISCO-PFC-EXT-MIB", "cpfcIfPriorityWaitTx"))
)
if mibBuilder.loadTexts:
    ciscoPfcExtIfPriorityWaitGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPfcExtIfPriorityWaitGroup.setDescription("A collection of object(s) for PFC pause timer value for each CoS of an interface capable of providing such information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoPfcExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 1, 1)
)
ciscoPfcExtMIBCompliance.setObjects(
      *(("CISCO-PFC-EXT-MIB", "ciscoPfcExtIfGroup"),
        ("CISCO-PFC-EXT-MIB", "ciscoPfcExtIfPriorityGroup"))
)
if mibBuilder.loadTexts:
    ciscoPfcExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPfcExtMIBCompliance.setDescription("The compliance statement for the CISCO-PFC-EXT-MIB.")

ciscoPfcExtMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 1, 2)
)
ciscoPfcExtMIBCompliance2.setObjects(
      *(("CISCO-PFC-EXT-MIB", "ciscoPfcExtIfGroup"),
        ("CISCO-PFC-EXT-MIB", "ciscoPfcExtIfPriorityGroup"),
        ("CISCO-PFC-EXT-MIB", "ciscoPfcExtWatchdogIfQueueGroup"))
)
if mibBuilder.loadTexts:
    ciscoPfcExtMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPfcExtMIBCompliance2.setDescription("The compliance statement for the CISCO-PFC-EXT-MIB.")

ciscoPfcExtMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 813, 2, 1, 3)
)
ciscoPfcExtMIBCompliance3.setObjects(
      *(("CISCO-PFC-EXT-MIB", "ciscoPfcExtIfGroup"),
        ("CISCO-PFC-EXT-MIB", "ciscoPfcExtIfPriorityGroup"),
        ("CISCO-PFC-EXT-MIB", "ciscoPfcExtWatchdogIfQueueGroup"),
        ("CISCO-PFC-EXT-MIB", "ciscoPfcExtIfPriorityWaitGroup"))
)
if mibBuilder.loadTexts:
    ciscoPfcExtMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPfcExtMIBCompliance3.setDescription("The compliance statement for the CISCO-PFC-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PFC-EXT-MIB",
    **{"ciscoPfcExtMIB": ciscoPfcExtMIB,
       "ciscoPfcExtMIBNotifs": ciscoPfcExtMIBNotifs,
       "ciscoPfcExtMIBObjects": ciscoPfcExtMIBObjects,
       "cpfcIfTable": cpfcIfTable,
       "cpfcIfEntry": cpfcIfEntry,
       "cpfcIfRequests": cpfcIfRequests,
       "cpfcIfIndications": cpfcIfIndications,
       "cpfcIfPriorityTable": cpfcIfPriorityTable,
       "cpfcIfPriorityEntry": cpfcIfPriorityEntry,
       "cpfcIfPriorityValue": cpfcIfPriorityValue,
       "cpfcIfPriorityRequests": cpfcIfPriorityRequests,
       "cpfcIfPriorityIndications": cpfcIfPriorityIndications,
       "cpfcWatchdogIfQueueInfoTable": cpfcWatchdogIfQueueInfoTable,
       "cpfcWatchdogIfQueueInfoEntry": cpfcWatchdogIfQueueInfoEntry,
       "cpfcWatchdogIfQueueNumber": cpfcWatchdogIfQueueNumber,
       "cpfcWatchdogIfQueueState": cpfcWatchdogIfQueueState,
       "cpfcWatchdogIfQueueShutdowns": cpfcWatchdogIfQueueShutdowns,
       "cpfcWatchdogIfQueueRestores": cpfcWatchdogIfQueueRestores,
       "cpfcWatchdogIfQueueTotalDropPkts": cpfcWatchdogIfQueueTotalDropPkts,
       "cpfcWatchdogIfQueueDropPkts": cpfcWatchdogIfQueueDropPkts,
       "cpfcWatchdogIfQueueDropInPkts": cpfcWatchdogIfQueueDropInPkts,
       "cpfcWatchdogIfQueueTotalDropInPkts": cpfcWatchdogIfQueueTotalDropInPkts,
       "cpfcIfPriorityWaitTable": cpfcIfPriorityWaitTable,
       "cpfcIfPriorityWaitEntry": cpfcIfPriorityWaitEntry,
       "cpfcIfPriorityWaitCoS": cpfcIfPriorityWaitCoS,
       "cpfcIfPriorityWaitRx": cpfcIfPriorityWaitRx,
       "cpfcIfPriorityWaitTx": cpfcIfPriorityWaitTx,
       "ciscoPfcExtMIBConform": ciscoPfcExtMIBConform,
       "ciscoPfcExtMIBCompliances": ciscoPfcExtMIBCompliances,
       "ciscoPfcExtMIBCompliance": ciscoPfcExtMIBCompliance,
       "ciscoPfcExtMIBCompliance2": ciscoPfcExtMIBCompliance2,
       "ciscoPfcExtMIBCompliance3": ciscoPfcExtMIBCompliance3,
       "ciscoPfcExtMIBGroups": ciscoPfcExtMIBGroups,
       "ciscoPfcExtIfGroup": ciscoPfcExtIfGroup,
       "ciscoPfcExtIfPriorityGroup": ciscoPfcExtIfPriorityGroup,
       "ciscoPfcExtWatchdogIfQueueGroup": ciscoPfcExtWatchdogIfQueueGroup,
       "ciscoPfcExtWatchdogIfQueueDropInPktGroup": ciscoPfcExtWatchdogIfQueueDropInPktGroup,
       "ciscoPfcExtIfPriorityWaitGroup": ciscoPfcExtIfPriorityWaitGroup}
)
