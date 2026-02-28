# SNMP MIB module (CISCO-CALL-HISTORY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CALL-HISTORY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:15 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoCallHistoryMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 27)
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMib.setRevisions(
        ("1995-08-15 00:00",
         "1995-07-20 00:00",
         "1995-08-15 00:00",
         "1996-11-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCallHistoryMib.setLastUpdated("9611190000Z")
if mibBuilder.loadTexts:
    ciscoCallHistoryMib.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCallHistoryMib.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wan@cisco.com")
if mibBuilder.loadTexts:
    ciscoCallHistoryMib.setDescription("The MIB module to describe and store the call information of the routers for accounting purposes.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCallHistoryMibObjects_ObjectIdentity = ObjectIdentity
ciscoCallHistoryMibObjects = _CiscoCallHistoryMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1)
)
_CiscoCallHistory_ObjectIdentity = ObjectIdentity
ciscoCallHistory = _CiscoCallHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1)
)


class _CiscoCallHistoryTableMaxLength_Type(Integer32):
    """Custom type ciscoCallHistoryTableMaxLength based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CiscoCallHistoryTableMaxLength_Type.__name__ = "Integer32"
_CiscoCallHistoryTableMaxLength_Object = MibScalar
ciscoCallHistoryTableMaxLength = _CiscoCallHistoryTableMaxLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 1),
    _CiscoCallHistoryTableMaxLength_Type()
)
ciscoCallHistoryTableMaxLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoCallHistoryTableMaxLength.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryTableMaxLength.setDescription("The upper limit on the number of entries that the ciscoCallHistoryTable may contain. A value of 0 will prevent any history from being retained. When this table is full, the oldest entry will be deleted and the new one will be created.")


class _CiscoCallHistoryRetainTimer_Type(Integer32):
    """Custom type ciscoCallHistoryRetainTimer based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CiscoCallHistoryRetainTimer_Type.__name__ = "Integer32"
_CiscoCallHistoryRetainTimer_Object = MibScalar
ciscoCallHistoryRetainTimer = _CiscoCallHistoryRetainTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 2),
    _CiscoCallHistoryRetainTimer_Type()
)
ciscoCallHistoryRetainTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoCallHistoryRetainTimer.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryRetainTimer.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoCallHistoryRetainTimer.setDescription("The minimum amount of time that an ciscoCallHistoryEntry will be maintained before being deleted. A value of 0 will prevent any history from being retained, but will not prevent callCompletion traps being genarated.")
_CiscoCallHistoryTable_Object = MibTable
ciscoCallHistoryTable = _CiscoCallHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ciscoCallHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryTable.setDescription("A table containing information about specific calls to a specific destination.")
_CiscoCallHistoryEntry_Object = MibTableRow
ciscoCallHistoryEntry = _CiscoCallHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1)
)
ciscoCallHistoryEntry.setIndexNames(
    (0, "CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryStartTime"),
    (0, "CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryIndex"),
)
if mibBuilder.loadTexts:
    ciscoCallHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryEntry.setDescription("The information regarding a single Connection.")
_CiscoCallHistoryStartTime_Type = TimeStamp
_CiscoCallHistoryStartTime_Object = MibTableColumn
ciscoCallHistoryStartTime = _CiscoCallHistoryStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 1),
    _CiscoCallHistoryStartTime_Type()
)
ciscoCallHistoryStartTime.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoCallHistoryStartTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryStartTime.setDescription("The value of sysUpTime when this call history entry was created. This will be useful for an NMS to retrieve all calls after a specific time.")


class _CiscoCallHistoryIndex_Type(Integer32):
    """Custom type ciscoCallHistoryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CiscoCallHistoryIndex_Type.__name__ = "Integer32"
_CiscoCallHistoryIndex_Object = MibTableColumn
ciscoCallHistoryIndex = _CiscoCallHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 2),
    _CiscoCallHistoryIndex_Type()
)
ciscoCallHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoCallHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryIndex.setDescription("Index variable to access the CallHistoryEntry objects of the ciscoCallHistoryTable.")


class _CiscoCallHistoryCallingNumber_Type(OctetString):
    """Custom type ciscoCallHistoryCallingNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiscoCallHistoryCallingNumber_Type.__name__ = "OctetString"
_CiscoCallHistoryCallingNumber_Object = MibTableColumn
ciscoCallHistoryCallingNumber = _CiscoCallHistoryCallingNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 3),
    _CiscoCallHistoryCallingNumber_Type()
)
ciscoCallHistoryCallingNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryCallingNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryCallingNumber.setDescription("The calling number for this call. If the number is not available, then it will have a length of zero. The variable is instantiated if this is an incoming call.")


class _CiscoCallHistoryCalledNumber_Type(OctetString):
    """Custom type ciscoCallHistoryCalledNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiscoCallHistoryCalledNumber_Type.__name__ = "OctetString"
_CiscoCallHistoryCalledNumber_Object = MibTableColumn
ciscoCallHistoryCalledNumber = _CiscoCallHistoryCalledNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 4),
    _CiscoCallHistoryCalledNumber_Type()
)
ciscoCallHistoryCalledNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryCalledNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryCalledNumber.setDescription("The number this call is connected to. This variable is instantiated if this is an outgoing call.")
_CiscoCallHistoryInterfaceNumber_Type = InterfaceIndex
_CiscoCallHistoryInterfaceNumber_Object = MibTableColumn
ciscoCallHistoryInterfaceNumber = _CiscoCallHistoryInterfaceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 5),
    _CiscoCallHistoryInterfaceNumber_Type()
)
ciscoCallHistoryInterfaceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryInterfaceNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryInterfaceNumber.setDescription("This is the ifIndex value of the highest number of interface through which the call was made.")


class _CiscoCallHistoryDestinationAddress_Type(OctetString):
    """Custom type ciscoCallHistoryDestinationAddress based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 60),
    )


_CiscoCallHistoryDestinationAddress_Type.__name__ = "OctetString"
_CiscoCallHistoryDestinationAddress_Object = MibTableColumn
ciscoCallHistoryDestinationAddress = _CiscoCallHistoryDestinationAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 6),
    _CiscoCallHistoryDestinationAddress_Type()
)
ciscoCallHistoryDestinationAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryDestinationAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryDestinationAddress.setDescription("The address of the host this call is connected to, if it is available. Most devices/routers connected to an interface have an address and this object will store that. The variable is not instantiated if it is not available.")
_CiscoCallHistoryDestinationHostName_Type = DisplayString
_CiscoCallHistoryDestinationHostName_Object = MibTableColumn
ciscoCallHistoryDestinationHostName = _CiscoCallHistoryDestinationHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 7),
    _CiscoCallHistoryDestinationHostName_Type()
)
ciscoCallHistoryDestinationHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryDestinationHostName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryDestinationHostName.setDescription("The name of the host this call is connected to. Most devices/routers connected to an interface have a name and this object will store that name.")


class _CiscoCallHistoryCallDisconnectCause_Type(Integer32):
    """Custom type ciscoCallHistoryCallDisconnectCause based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("normalDisconnectSent", 2),
          ("normalDisconnectReceived", 3),
          ("networkOutOfOrder", 4),
          ("callRejected", 5),
          ("userBusy", 6),
          ("noCircuitChannelAvailable", 7),
          ("interworkingError", 8))
    )


_CiscoCallHistoryCallDisconnectCause_Type.__name__ = "Integer32"
_CiscoCallHistoryCallDisconnectCause_Object = MibTableColumn
ciscoCallHistoryCallDisconnectCause = _CiscoCallHistoryCallDisconnectCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 8),
    _CiscoCallHistoryCallDisconnectCause_Type()
)
ciscoCallHistoryCallDisconnectCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryCallDisconnectCause.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryCallDisconnectCause.setDescription("The reason for the call termination.")
_CiscoCallHistoryCallConnectionTime_Type = TimeStamp
_CiscoCallHistoryCallConnectionTime_Object = MibTableColumn
ciscoCallHistoryCallConnectionTime = _CiscoCallHistoryCallConnectionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 9),
    _CiscoCallHistoryCallConnectionTime_Type()
)
ciscoCallHistoryCallConnectionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryCallConnectionTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryCallConnectionTime.setDescription("The value of sysUpTime when the call was connected.")
_CiscoCallHistoryCallDisconnectTime_Type = TimeStamp
_CiscoCallHistoryCallDisconnectTime_Object = MibTableColumn
ciscoCallHistoryCallDisconnectTime = _CiscoCallHistoryCallDisconnectTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 10),
    _CiscoCallHistoryCallDisconnectTime_Type()
)
ciscoCallHistoryCallDisconnectTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryCallDisconnectTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryCallDisconnectTime.setDescription("The value of sysUpTime when the call got disconnected last.")
_CiscoCallHistoryDialReason_Type = DisplayString
_CiscoCallHistoryDialReason_Object = MibTableColumn
ciscoCallHistoryDialReason = _CiscoCallHistoryDialReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 11),
    _CiscoCallHistoryDialReason_Type()
)
ciscoCallHistoryDialReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryDialReason.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryDialReason.setDescription("The reason for initiating this call. This may include the destination address of the interesting packet that forced us to dial. This variable is instantiated for an outgoing call.")
_CiscoCallHistoryConnectTimeOfDay_Type = DisplayString
_CiscoCallHistoryConnectTimeOfDay_Object = MibTableColumn
ciscoCallHistoryConnectTimeOfDay = _CiscoCallHistoryConnectTimeOfDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 12),
    _CiscoCallHistoryConnectTimeOfDay_Type()
)
ciscoCallHistoryConnectTimeOfDay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryConnectTimeOfDay.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryConnectTimeOfDay.setDescription("The time of day at the time of call connect.")
_CiscoCallHistoryDisconnectTimeOfDay_Type = DisplayString
_CiscoCallHistoryDisconnectTimeOfDay_Object = MibTableColumn
ciscoCallHistoryDisconnectTimeOfDay = _CiscoCallHistoryDisconnectTimeOfDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 13),
    _CiscoCallHistoryDisconnectTimeOfDay_Type()
)
ciscoCallHistoryDisconnectTimeOfDay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryDisconnectTimeOfDay.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryDisconnectTimeOfDay.setDescription("The time of day when the call disconnected.")
_CiscoCallHistoryTransmitPackets_Type = Integer32
_CiscoCallHistoryTransmitPackets_Object = MibTableColumn
ciscoCallHistoryTransmitPackets = _CiscoCallHistoryTransmitPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 14),
    _CiscoCallHistoryTransmitPackets_Type()
)
ciscoCallHistoryTransmitPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryTransmitPackets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryTransmitPackets.setDescription("Number of packets transmitted when this call was up.")
_CiscoCallHistoryTransmitBytes_Type = Integer32
_CiscoCallHistoryTransmitBytes_Object = MibTableColumn
ciscoCallHistoryTransmitBytes = _CiscoCallHistoryTransmitBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 15),
    _CiscoCallHistoryTransmitBytes_Type()
)
ciscoCallHistoryTransmitBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryTransmitBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryTransmitBytes.setDescription("Number of Bytes transmitted when this call was up.")
_CiscoCallHistoryReceivePackets_Type = Integer32
_CiscoCallHistoryReceivePackets_Object = MibTableColumn
ciscoCallHistoryReceivePackets = _CiscoCallHistoryReceivePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 16),
    _CiscoCallHistoryReceivePackets_Type()
)
ciscoCallHistoryReceivePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryReceivePackets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryReceivePackets.setDescription("Number of packets received when this call was up.")
_CiscoCallHistoryReceiveBytes_Type = Integer32
_CiscoCallHistoryReceiveBytes_Object = MibTableColumn
ciscoCallHistoryReceiveBytes = _CiscoCallHistoryReceiveBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 17),
    _CiscoCallHistoryReceiveBytes_Type()
)
ciscoCallHistoryReceiveBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryReceiveBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryReceiveBytes.setDescription("Number of Bytes received when this call was up.")


class _CiscoCallHistoryRecordedUnits_Type(Integer32):
    """Custom type ciscoCallHistoryRecordedUnits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CiscoCallHistoryRecordedUnits_Type.__name__ = "Integer32"
_CiscoCallHistoryRecordedUnits_Object = MibTableColumn
ciscoCallHistoryRecordedUnits = _CiscoCallHistoryRecordedUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 18),
    _CiscoCallHistoryRecordedUnits_Type()
)
ciscoCallHistoryRecordedUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryRecordedUnits.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryRecordedUnits.setReference("ISDN AOC supplementary service DSS1 protocol ETS 300 182")
if mibBuilder.loadTexts:
    ciscoCallHistoryRecordedUnits.setDescription("Advice of Charge recorded units when this call was up.")
_CiscoCallHistoryCurrency_Type = DisplayString
_CiscoCallHistoryCurrency_Object = MibTableColumn
ciscoCallHistoryCurrency = _CiscoCallHistoryCurrency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 19),
    _CiscoCallHistoryCurrency_Type()
)
ciscoCallHistoryCurrency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryCurrency.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryCurrency.setReference("ISDN AOC supplementary service DSS1 protocol ETS 300 182")
if mibBuilder.loadTexts:
    ciscoCallHistoryCurrency.setDescription("Advice of Charge currency type.")


class _CiscoCallHistoryCurrencyAmount_Type(Integer32):
    """Custom type ciscoCallHistoryCurrencyAmount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CiscoCallHistoryCurrencyAmount_Type.__name__ = "Integer32"
_CiscoCallHistoryCurrencyAmount_Object = MibTableColumn
ciscoCallHistoryCurrencyAmount = _CiscoCallHistoryCurrencyAmount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 20),
    _CiscoCallHistoryCurrencyAmount_Type()
)
ciscoCallHistoryCurrencyAmount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryCurrencyAmount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryCurrencyAmount.setReference("ISDN AOC supplementary service DSS1 protocol ETS 300 182")
if mibBuilder.loadTexts:
    ciscoCallHistoryCurrencyAmount.setDescription("Advice of Charge currency amount when this call was up.")


class _CiscoCallHistoryMultiplier_Type(Integer32):
    """Custom type ciscoCallHistoryMultiplier based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("oneThousandth", 0),
          ("oneHundreth", 1),
          ("oneTenth", 2),
          ("one", 3),
          ("ten", 4),
          ("hundred", 5),
          ("thousand", 6))
    )


_CiscoCallHistoryMultiplier_Type.__name__ = "Integer32"
_CiscoCallHistoryMultiplier_Object = MibTableColumn
ciscoCallHistoryMultiplier = _CiscoCallHistoryMultiplier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 1, 1, 3, 1, 21),
    _CiscoCallHistoryMultiplier_Type()
)
ciscoCallHistoryMultiplier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCallHistoryMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryMultiplier.setReference("ISDN AOC supplementary service DSS1 protocol ETS 300 182")
if mibBuilder.loadTexts:
    ciscoCallHistoryMultiplier.setDescription("Advice of Charge multiplier for currency amount")
_CiscoCallHistoryMibConformance_ObjectIdentity = ObjectIdentity
ciscoCallHistoryMibConformance = _CiscoCallHistoryMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2)
)
_CiscoCallHistoryMibCompliances_ObjectIdentity = ObjectIdentity
ciscoCallHistoryMibCompliances = _CiscoCallHistoryMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 1)
)
_CiscoCallHistoryMibGroups_ObjectIdentity = ObjectIdentity
ciscoCallHistoryMibGroups = _CiscoCallHistoryMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 2)
)

# Managed Objects groups

ciscoCallHistoryMibGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 2, 1)
)
ciscoCallHistoryMibGroup.setObjects(
      *(("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallingNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCalledNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryInterfaceNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDestinationAddress"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDestinationHostName"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallDisconnectCause"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallConnectionTime"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallDisconnectTime"))
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMibGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoCallHistoryMibGroup.setDescription("A collection of objects providing the call History MIB capability.")

ciscoCallHistoryMibGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 2, 2)
)
ciscoCallHistoryMibGroupRev1.setObjects(
      *(("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallingNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCalledNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryInterfaceNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDestinationAddress"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDestinationHostName"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallDisconnectCause"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallConnectionTime"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallDisconnectTime"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDialReason"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryConnectTimeOfDay"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDisconnectTimeOfDay"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryTransmitPackets"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryTransmitBytes"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryReceivePackets"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryReceiveBytes"))
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMibGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoCallHistoryMibGroupRev1.setDescription("A collection of objects providing the call History MIB capability.")

ciscoCallHistoryMibGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 2, 3)
)
ciscoCallHistoryMibGroupRev2.setObjects(
      *(("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallingNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCalledNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryInterfaceNumber"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDestinationAddress"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDestinationHostName"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallDisconnectCause"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallConnectionTime"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCallDisconnectTime"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDialReason"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryConnectTimeOfDay"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryDisconnectTimeOfDay"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryTransmitPackets"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryTransmitBytes"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryReceivePackets"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryReceiveBytes"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryRecordedUnits"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCurrency"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryCurrencyAmount"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryMultiplier"))
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMibGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryMibGroupRev2.setDescription("A collection of objects providing the call History MIB capability.")

ciscoCallHistoryMibGlobalsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 2, 4)
)
ciscoCallHistoryMibGlobalsGroup.setObjects(
      *(("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryTableMaxLength"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryRetainTimer"))
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMibGlobalsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCallHistoryMibGlobalsGroup.setDescription("A collection of objects providing control over the retention of call History.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCallHistoryMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 1, 1)
)
ciscoCallHistoryMibCompliance.setObjects(
    ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryMibGroup")
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMibCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCallHistoryMibCompliance.setDescription("The compliance statement for entities which implement the Cisco call History MIB")

ciscoCallHistoryMibComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 1, 2)
)
ciscoCallHistoryMibComplianceRev1.setObjects(
    ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryMibGroupRev1")
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMibComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCallHistoryMibComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco call History MIB")

ciscoCallHistoryMibComplianceV11R01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 1, 3)
)
ciscoCallHistoryMibComplianceV11R01.setObjects(
      *(("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryMibGroupRev1"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryMibGlobalsGroup"))
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMibComplianceV11R01.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCallHistoryMibComplianceV11R01.setDescription("The compliance statement for entities which implement the Cisco call History MIB")

ciscoCallHistoryMibComplianceV11R02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 27, 2, 1, 4)
)
ciscoCallHistoryMibComplianceV11R02.setObjects(
      *(("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryMibGroupRev2"),
        ("CISCO-CALL-HISTORY-MIB", "ciscoCallHistoryMibGlobalsGroup"))
)
if mibBuilder.loadTexts:
    ciscoCallHistoryMibComplianceV11R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCallHistoryMibComplianceV11R02.setDescription("The compliance statement for entities which implement the Cisco call History MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CALL-HISTORY-MIB",
    **{"ciscoCallHistoryMib": ciscoCallHistoryMib,
       "ciscoCallHistoryMibObjects": ciscoCallHistoryMibObjects,
       "ciscoCallHistory": ciscoCallHistory,
       "ciscoCallHistoryTableMaxLength": ciscoCallHistoryTableMaxLength,
       "ciscoCallHistoryRetainTimer": ciscoCallHistoryRetainTimer,
       "ciscoCallHistoryTable": ciscoCallHistoryTable,
       "ciscoCallHistoryEntry": ciscoCallHistoryEntry,
       "ciscoCallHistoryStartTime": ciscoCallHistoryStartTime,
       "ciscoCallHistoryIndex": ciscoCallHistoryIndex,
       "ciscoCallHistoryCallingNumber": ciscoCallHistoryCallingNumber,
       "ciscoCallHistoryCalledNumber": ciscoCallHistoryCalledNumber,
       "ciscoCallHistoryInterfaceNumber": ciscoCallHistoryInterfaceNumber,
       "ciscoCallHistoryDestinationAddress": ciscoCallHistoryDestinationAddress,
       "ciscoCallHistoryDestinationHostName": ciscoCallHistoryDestinationHostName,
       "ciscoCallHistoryCallDisconnectCause": ciscoCallHistoryCallDisconnectCause,
       "ciscoCallHistoryCallConnectionTime": ciscoCallHistoryCallConnectionTime,
       "ciscoCallHistoryCallDisconnectTime": ciscoCallHistoryCallDisconnectTime,
       "ciscoCallHistoryDialReason": ciscoCallHistoryDialReason,
       "ciscoCallHistoryConnectTimeOfDay": ciscoCallHistoryConnectTimeOfDay,
       "ciscoCallHistoryDisconnectTimeOfDay": ciscoCallHistoryDisconnectTimeOfDay,
       "ciscoCallHistoryTransmitPackets": ciscoCallHistoryTransmitPackets,
       "ciscoCallHistoryTransmitBytes": ciscoCallHistoryTransmitBytes,
       "ciscoCallHistoryReceivePackets": ciscoCallHistoryReceivePackets,
       "ciscoCallHistoryReceiveBytes": ciscoCallHistoryReceiveBytes,
       "ciscoCallHistoryRecordedUnits": ciscoCallHistoryRecordedUnits,
       "ciscoCallHistoryCurrency": ciscoCallHistoryCurrency,
       "ciscoCallHistoryCurrencyAmount": ciscoCallHistoryCurrencyAmount,
       "ciscoCallHistoryMultiplier": ciscoCallHistoryMultiplier,
       "ciscoCallHistoryMibConformance": ciscoCallHistoryMibConformance,
       "ciscoCallHistoryMibCompliances": ciscoCallHistoryMibCompliances,
       "ciscoCallHistoryMibCompliance": ciscoCallHistoryMibCompliance,
       "ciscoCallHistoryMibComplianceRev1": ciscoCallHistoryMibComplianceRev1,
       "ciscoCallHistoryMibComplianceV11R01": ciscoCallHistoryMibComplianceV11R01,
       "ciscoCallHistoryMibComplianceV11R02": ciscoCallHistoryMibComplianceV11R02,
       "ciscoCallHistoryMibGroups": ciscoCallHistoryMibGroups,
       "ciscoCallHistoryMibGroup": ciscoCallHistoryMibGroup,
       "ciscoCallHistoryMibGroupRev1": ciscoCallHistoryMibGroupRev1,
       "ciscoCallHistoryMibGroupRev2": ciscoCallHistoryMibGroupRev2,
       "ciscoCallHistoryMibGlobalsGroup": ciscoCallHistoryMibGlobalsGroup}
)
