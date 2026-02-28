# SNMP MIB module (DS3-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DS3-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:28:55 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(PerfCurrentCount,
 PerfIntervalCount,
 PerfTotalCount) = mibBuilder.importSymbols(
    "PerfHist-TC-MIB",
    "PerfCurrentCount",
    "PerfIntervalCount",
    "PerfTotalCount")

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
 iso,
 transmission) = mibBuilder.importSymbols(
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
    "iso",
    "transmission")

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

ds3 = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 30)
)
if mibBuilder.loadTexts:
    ds3.setLastUpdated("9808012130Z")
if mibBuilder.loadTexts:
    ds3.setOrganization("IETF Trunk MIB Working Group")
if mibBuilder.loadTexts:
    ds3.setContactInfo(" David Fowler Postal: Newbridge Networks Corporation 600 March Road Kanata, Ontario, Canada K2K 2E6 Tel: +1 613 591 3600 Fax: +1 613 599 3667 E-mail: davef@newbridge.com")
if mibBuilder.loadTexts:
    ds3.setDescription("The is the MIB module that describes DS3 and E3 interfaces objects.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Dsx3ConfigTable_Object = MibTable
dsx3ConfigTable = _Dsx3ConfigTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5)
)
if mibBuilder.loadTexts:
    dsx3ConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3ConfigTable.setDescription("The DS3/E3 Configuration table.")
_Dsx3ConfigEntry_Object = MibTableRow
dsx3ConfigEntry = _Dsx3ConfigEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1)
)
dsx3ConfigEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3LineIndex"),
)
if mibBuilder.loadTexts:
    dsx3ConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx3ConfigEntry.setDescription("An entry in the DS3/E3 Configuration table.")
_Dsx3LineIndex_Type = InterfaceIndex
_Dsx3LineIndex_Object = MibTableColumn
dsx3LineIndex = _Dsx3LineIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 1),
    _Dsx3LineIndex_Type()
)
dsx3LineIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3LineIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LineIndex.setDescription("This object should be made equal to ifIndex. The next paragraph describes its previous usage. Making the object equal to ifIndex allows propoer use of ifStackTable. Previously, this object was the identifier of a DS3/E3 Interface on a managed device. If there is an ifEntry that is directly associated with this and only this DS3/E3 interface, it should have the same value as ifIndex. Otherwise, number the dsx3LineIndices with an unique identifier following the rules of choosing a number that is greater than ifNumber and numbering the inside interfaces (e.g., equipment side) with even numbers and outside interfaces (e.g, network side) with odd numbers.")
_Dsx3IfIndex_Type = InterfaceIndex
_Dsx3IfIndex_Object = MibTableColumn
dsx3IfIndex = _Dsx3IfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 2),
    _Dsx3IfIndex_Type()
)
dsx3IfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx3IfIndex.setDescription("This value for this object is equal to the value of ifIndex from the Interfaces table of MIB II (RFC 1213).")


class _Dsx3TimeElapsed_Type(Integer32):
    """Custom type dsx3TimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_Dsx3TimeElapsed_Type.__name__ = "Integer32"
_Dsx3TimeElapsed_Object = MibTableColumn
dsx3TimeElapsed = _Dsx3TimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 3),
    _Dsx3TimeElapsed_Type()
)
dsx3TimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the near end current error- measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _Dsx3ValidIntervals_Type(Integer32):
    """Custom type dsx3ValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Dsx3ValidIntervals_Type.__name__ = "Integer32"
_Dsx3ValidIntervals_Object = MibTableColumn
dsx3ValidIntervals = _Dsx3ValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 4),
    _Dsx3ValidIntervals_Type()
)
dsx3ValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3ValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    dsx3ValidIntervals.setDescription("The number of previous near end intervals for which data was collected. The value will be 96 unless the interface was brought online within the last 24 hours, in which case the value will be the number of complete 15 minute near end intervals since the interface has been online. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this interval is the maximum interval number for which data is available.")


class _Dsx3LineType_Type(Integer32):
    """Custom type dsx3LineType based on Integer32"""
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
        *(("dsx3other", 1),
          ("dsx3M23", 2),
          ("dsx3SYNTRAN", 3),
          ("dsx3CbitParity", 4),
          ("dsx3ClearChannel", 5),
          ("e3other", 6),
          ("e3Framed", 7),
          ("e3Plcp", 8))
    )


_Dsx3LineType_Type.__name__ = "Integer32"
_Dsx3LineType_Object = MibTableColumn
dsx3LineType = _Dsx3LineType_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 5),
    _Dsx3LineType_Type()
)
dsx3LineType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3LineType.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LineType.setDescription("This variable indicates the variety of DS3 C-bit or E3 application implementing this interface. The type of interface affects the interpretation of the usage and error statistics. The rate of DS3 is 44.736 Mbps and E3 is 34.368 Mbps. The dsx3ClearChannel value means that the C-bits are not used except for sending/receiving AIS. The values, in sequence, describe: TITLE: SPECIFICATION: dsx3M23 ANSI T1.107-1988 [9] dsx3SYNTRAN ANSI T1.107-1988 [9] dsx3CbitParity ANSI T1.107a-1990 [9a] dsx3ClearChannel ANSI T1.102-1987 [8] e3Framed CCITT G.751 [12] e3Plcp ETSI T/NA(91)18 [13].")


class _Dsx3LineCoding_Type(Integer32):
    """Custom type dsx3LineCoding based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("dsx3Other", 1),
          ("dsx3B3ZS", 2),
          ("e3HDB3", 3))
    )


_Dsx3LineCoding_Type.__name__ = "Integer32"
_Dsx3LineCoding_Object = MibTableColumn
dsx3LineCoding = _Dsx3LineCoding_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 6),
    _Dsx3LineCoding_Type()
)
dsx3LineCoding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3LineCoding.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LineCoding.setDescription("This variable describes the variety of Zero Code Suppression used on this interface, which in turn affects a number of its characteristics. dsx3B3ZS and e3HDB3 refer to the use of specified patterns of normal bits and bipolar violations which are used to replace sequences of zero bits of a specified length.")


class _Dsx3SendCode_Type(Integer32):
    """Custom type dsx3SendCode based on Integer32"""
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
        *(("dsx3SendNoCode", 1),
          ("dsx3SendLineCode", 2),
          ("dsx3SendPayloadCode", 3),
          ("dsx3SendResetCode", 4),
          ("dsx3SendDS1LoopCode", 5),
          ("dsx3SendTestPattern", 6))
    )


_Dsx3SendCode_Type.__name__ = "Integer32"
_Dsx3SendCode_Object = MibTableColumn
dsx3SendCode = _Dsx3SendCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 7),
    _Dsx3SendCode_Type()
)
dsx3SendCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3SendCode.setStatus("current")
if mibBuilder.loadTexts:
    dsx3SendCode.setDescription("This variable indicates what type of code is being sent across the DS3/E3 interface by the device. (These are optional for E3 interfaces.) Setting this variable causes the interface to begin sending the code requested. The values mean: dsx3SendNoCode sending looped or normal data dsx3SendLineCode sending a request for a line loopback dsx3SendPayloadCode sending a request for a payload loopback (i.e., all DS1/E1s in a DS3/E3 frame) dsx3SendResetCode sending a loopback deactivation request dsx3SendDS1LoopCode requesting to loopback a particular DS1/E1 within a DS3/E3 frame. The DS1/E1 is indicated in dsx3Ds1ForRemoteLoop. dsx3SendTestPattern sending a test pattern.")


class _Dsx3CircuitIdentifier_Type(DisplayString):
    """Custom type dsx3CircuitIdentifier based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_Dsx3CircuitIdentifier_Type.__name__ = "DisplayString"
_Dsx3CircuitIdentifier_Object = MibTableColumn
dsx3CircuitIdentifier = _Dsx3CircuitIdentifier_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 8),
    _Dsx3CircuitIdentifier_Type()
)
dsx3CircuitIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3CircuitIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CircuitIdentifier.setDescription("This variable contains the transmission vendor's circuit identifier, for the purpose of facilitating troubleshooting.")


class _Dsx3LoopbackConfig_Type(Integer32):
    """Custom type dsx3LoopbackConfig based on Integer32"""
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
        *(("dsx3NoLoop", 1),
          ("dsx3PayloadLoop", 2),
          ("dsx3LineLoop", 3),
          ("dsx3OtherLoop", 4),
          ("dsx3InwardLoop", 5),
          ("dsx3DualLoop", 6))
    )


_Dsx3LoopbackConfig_Type.__name__ = "Integer32"
_Dsx3LoopbackConfig_Object = MibTableColumn
dsx3LoopbackConfig = _Dsx3LoopbackConfig_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 9),
    _Dsx3LoopbackConfig_Type()
)
dsx3LoopbackConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3LoopbackConfig.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LoopbackConfig.setDescription("This variable represents the desired loopback configuration of the DS3/E3 interface. The values mean: dsx3NoLoop Not in the loopback state. A device that is not capable of performing a loopback on the interface shall always return this as its value. dsx3PayloadLoop The received signal at this interface is looped through the device. Typically the received signal is looped back for retransmission after it has passed through the device's framing function. dsx3LineLoop The received signal at this interface does not go through the device (minimum penetration) but is looped back out. dsx3OtherLoop Loopbacks that are not defined here. dsx3InwardLoop The sent signal at this interface is looped back through the device. dsx3DualLoop Both dsx1LineLoop and dsx1InwardLoop will be active simultaneously.")


class _Dsx3LineStatus_Type(Integer32):
    """Custom type dsx3LineStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_Dsx3LineStatus_Type.__name__ = "Integer32"
_Dsx3LineStatus_Object = MibTableColumn
dsx3LineStatus = _Dsx3LineStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 10),
    _Dsx3LineStatus_Type()
)
dsx3LineStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3LineStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LineStatus.setDescription("This variable indicates the Line Status of the interface. It contains loopback state information and failure state information. The dsx3LineStatus is a bit map represented as a sum, therefore, it can represent multiple failures and a loopback (see dsx3LoopbackConfig object for the type of loopback) simultaneously. The dsx3NoAlarm must be set if and only if no other flag is set. If the dsx3loopbackState bit is set, the loopback in effect can be determined from the dsx3loopbackConfig object. The various bit positions are: 1 dsx3NoAlarm No alarm present 2 dsx3RcvRAIFailure Receiving Yellow/Remote Alarm Indication 4 dsx3XmitRAIAlarm Transmitting Yellow/Remote Alarm Indication 8 dsx3RcvAIS Receiving AIS failure state 16 dsx3XmitAIS Transmitting AIS 32 dsx3LOF Receiving LOF failure state 64 dsx3LOS Receiving LOS failure state 128 dsx3LoopbackState Looping the received signal 256 dsx3RcvTestCode Receiving a Test Pattern 512 dsx3OtherFailure any line status not defined here 1024 dsx3UnavailSigState Near End in Unavailable Signal State 2048 dsx3NetEquipOOS Carrier Equipment Out of Service")


class _Dsx3TransmitClockSource_Type(Integer32):
    """Custom type dsx3TransmitClockSource based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("loopTiming", 1),
          ("localTiming", 2),
          ("throughTiming", 3))
    )


_Dsx3TransmitClockSource_Type.__name__ = "Integer32"
_Dsx3TransmitClockSource_Object = MibTableColumn
dsx3TransmitClockSource = _Dsx3TransmitClockSource_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 11),
    _Dsx3TransmitClockSource_Type()
)
dsx3TransmitClockSource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3TransmitClockSource.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TransmitClockSource.setDescription("The source of Transmit Clock. loopTiming indicates that the recovered receive clock is used as the transmit clock. localTiming indicates that a local clock source is used or that an external clock is attached to the box containing the interface. throughTiming indicates that transmit clock is derived from the recovered receive clock of another DS3 interface.")


class _Dsx3InvalidIntervals_Type(Integer32):
    """Custom type dsx3InvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Dsx3InvalidIntervals_Type.__name__ = "Integer32"
_Dsx3InvalidIntervals_Object = MibTableColumn
dsx3InvalidIntervals = _Dsx3InvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 12),
    _Dsx3InvalidIntervals_Type()
)
dsx3InvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3InvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    dsx3InvalidIntervals.setDescription("The number of intervals in the range from 0 to dsx3ValidIntervals for which no data is available. This object will typically be zero except in cases where the data for some intervals are not available (e.g., in proxy situations).")


class _Dsx3LineLength_Type(Integer32):
    """Custom type dsx3LineLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64000),
    )


_Dsx3LineLength_Type.__name__ = "Integer32"
_Dsx3LineLength_Object = MibTableColumn
dsx3LineLength = _Dsx3LineLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 13),
    _Dsx3LineLength_Type()
)
dsx3LineLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3LineLength.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LineLength.setUnits("meters")
if mibBuilder.loadTexts:
    dsx3LineLength.setDescription("The length of the ds3 line in meters. This object provides information for line build out circuitry if it exists and can use this object to adjust the line build out.")
_Dsx3LineStatusLastChange_Type = TimeStamp
_Dsx3LineStatusLastChange_Object = MibTableColumn
dsx3LineStatusLastChange = _Dsx3LineStatusLastChange_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 14),
    _Dsx3LineStatusLastChange_Type()
)
dsx3LineStatusLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3LineStatusLastChange.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LineStatusLastChange.setDescription("The value of MIB II's sysUpTime object at the time this DS3/E3 entered its current line status state. If the current state was entered prior to the last re-initialization of the proxy-agent, then this object contains a zero value.")


class _Dsx3LineStatusChangeTrapEnable_Type(Integer32):
    """Custom type dsx3LineStatusChangeTrapEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_Dsx3LineStatusChangeTrapEnable_Type.__name__ = "Integer32"
_Dsx3LineStatusChangeTrapEnable_Object = MibTableColumn
dsx3LineStatusChangeTrapEnable = _Dsx3LineStatusChangeTrapEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 15),
    _Dsx3LineStatusChangeTrapEnable_Type()
)
dsx3LineStatusChangeTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3LineStatusChangeTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LineStatusChangeTrapEnable.setDescription("Indicates whether dsx3LineStatusChange traps should be generated for this interface.")


class _Dsx3LoopbackStatus_Type(Integer32):
    """Custom type dsx3LoopbackStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_Dsx3LoopbackStatus_Type.__name__ = "Integer32"
_Dsx3LoopbackStatus_Object = MibTableColumn
dsx3LoopbackStatus = _Dsx3LoopbackStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 16),
    _Dsx3LoopbackStatus_Type()
)
dsx3LoopbackStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3LoopbackStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsx3LoopbackStatus.setDescription("This variable represents the current state of the loopback on the DS3 interface. It contains information about loopbacks established by a manager and remotely from the far end. The dsx3LoopbackStatus is a bit map represented as a sum, therefore is can represent multiple loopbacks simultaneously. The various bit positions are: 1 dsx3NoLoopback 2 dsx3NearEndPayloadLoopback 4 dsx3NearEndLineLoopback 8 dsx3NearEndOtherLoopback 16 dsx3NearEndInwardLoopback 32 dsx3FarEndPayloadLoopback 64 dsx3FarEndLineLoopback")


class _Dsx3Channelization_Type(Integer32):
    """Custom type dsx3Channelization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("enabledDs1", 2),
          ("enabledDs2", 3))
    )


_Dsx3Channelization_Type.__name__ = "Integer32"
_Dsx3Channelization_Object = MibTableColumn
dsx3Channelization = _Dsx3Channelization_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 17),
    _Dsx3Channelization_Type()
)
dsx3Channelization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3Channelization.setStatus("current")
if mibBuilder.loadTexts:
    dsx3Channelization.setDescription("Indicates whether this ds3/e3 is channelized or unchannelized. The value of enabledDs1 indicates that this is a DS3 channelized into DS1s. The value of enabledDs3 indicated that this is a DS3 channelized into DS2s. Setting this object will cause the creation or deletion of DS2 or DS1 entries in the ifTable. ")


class _Dsx3Ds1ForRemoteLoop_Type(Integer32):
    """Custom type dsx3Ds1ForRemoteLoop based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 29),
    )


_Dsx3Ds1ForRemoteLoop_Type.__name__ = "Integer32"
_Dsx3Ds1ForRemoteLoop_Object = MibTableColumn
dsx3Ds1ForRemoteLoop = _Dsx3Ds1ForRemoteLoop_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 5, 1, 18),
    _Dsx3Ds1ForRemoteLoop_Type()
)
dsx3Ds1ForRemoteLoop.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3Ds1ForRemoteLoop.setStatus("current")
if mibBuilder.loadTexts:
    dsx3Ds1ForRemoteLoop.setDescription("Indicates which ds1/e1 on this ds3/e3 will be indicated in the remote ds1 loopback request. A value of 0 means no DS1 will be looped. A value of 29 means all ds1s/e1s will be looped.")
_Dsx3CurrentTable_Object = MibTable
dsx3CurrentTable = _Dsx3CurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6)
)
if mibBuilder.loadTexts:
    dsx3CurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentTable.setDescription("The DS3/E3 current table contains various statistics being collected for the current 15 minute interval.")
_Dsx3CurrentEntry_Object = MibTableRow
dsx3CurrentEntry = _Dsx3CurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1)
)
dsx3CurrentEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3CurrentIndex"),
)
if mibBuilder.loadTexts:
    dsx3CurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentEntry.setDescription("An entry in the DS3/E3 Current table.")
_Dsx3CurrentIndex_Type = InterfaceIndex
_Dsx3CurrentIndex_Object = MibTableColumn
dsx3CurrentIndex = _Dsx3CurrentIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 1),
    _Dsx3CurrentIndex_Type()
)
dsx3CurrentIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentIndex.setDescription("The index value which uniquely identifies the DS3/E3 interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value an dsx3LineIndex object instance.")
_Dsx3CurrentPESs_Type = PerfCurrentCount
_Dsx3CurrentPESs_Object = MibTableColumn
dsx3CurrentPESs = _Dsx3CurrentPESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 2),
    _Dsx3CurrentPESs_Type()
)
dsx3CurrentPESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentPESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentPESs.setDescription("The counter associated with the number of P-bit Errored Seconds.")
_Dsx3CurrentPSESs_Type = PerfCurrentCount
_Dsx3CurrentPSESs_Object = MibTableColumn
dsx3CurrentPSESs = _Dsx3CurrentPSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 3),
    _Dsx3CurrentPSESs_Type()
)
dsx3CurrentPSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentPSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentPSESs.setDescription("The counter associated with the number of P-bit Severely Errored Seconds.")
_Dsx3CurrentSEFSs_Type = PerfCurrentCount
_Dsx3CurrentSEFSs_Object = MibTableColumn
dsx3CurrentSEFSs = _Dsx3CurrentSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 4),
    _Dsx3CurrentSEFSs_Type()
)
dsx3CurrentSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentSEFSs.setDescription("The counter associated with the number of Severely Errored Framing Seconds.")
_Dsx3CurrentUASs_Type = PerfCurrentCount
_Dsx3CurrentUASs_Object = MibTableColumn
dsx3CurrentUASs = _Dsx3CurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 5),
    _Dsx3CurrentUASs_Type()
)
dsx3CurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentUASs.setDescription("The counter associated with the number of Unavailable Seconds.")
_Dsx3CurrentLCVs_Type = PerfCurrentCount
_Dsx3CurrentLCVs_Object = MibTableColumn
dsx3CurrentLCVs = _Dsx3CurrentLCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 6),
    _Dsx3CurrentLCVs_Type()
)
dsx3CurrentLCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentLCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentLCVs.setDescription("The counter associated with the number of Line Coding Violations.")
_Dsx3CurrentPCVs_Type = PerfCurrentCount
_Dsx3CurrentPCVs_Object = MibTableColumn
dsx3CurrentPCVs = _Dsx3CurrentPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 7),
    _Dsx3CurrentPCVs_Type()
)
dsx3CurrentPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentPCVs.setDescription("The counter associated with the number of P-bit Coding Violations.")
_Dsx3CurrentLESs_Type = PerfCurrentCount
_Dsx3CurrentLESs_Object = MibTableColumn
dsx3CurrentLESs = _Dsx3CurrentLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 8),
    _Dsx3CurrentLESs_Type()
)
dsx3CurrentLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentLESs.setDescription("The number of Line Errored Seconds.")
_Dsx3CurrentCCVs_Type = PerfCurrentCount
_Dsx3CurrentCCVs_Object = MibTableColumn
dsx3CurrentCCVs = _Dsx3CurrentCCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 9),
    _Dsx3CurrentCCVs_Type()
)
dsx3CurrentCCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentCCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentCCVs.setDescription("The number of C-bit Coding Violations.")
_Dsx3CurrentCESs_Type = PerfCurrentCount
_Dsx3CurrentCESs_Object = MibTableColumn
dsx3CurrentCESs = _Dsx3CurrentCESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 10),
    _Dsx3CurrentCESs_Type()
)
dsx3CurrentCESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentCESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentCESs.setDescription("The number of C-bit Errored Seconds.")
_Dsx3CurrentCSESs_Type = PerfCurrentCount
_Dsx3CurrentCSESs_Object = MibTableColumn
dsx3CurrentCSESs = _Dsx3CurrentCSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 6, 1, 11),
    _Dsx3CurrentCSESs_Type()
)
dsx3CurrentCSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3CurrentCSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3CurrentCSESs.setDescription("The number of C-bit Severely Errored Seconds.")
_Dsx3IntervalTable_Object = MibTable
dsx3IntervalTable = _Dsx3IntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7)
)
if mibBuilder.loadTexts:
    dsx3IntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalTable.setDescription("The DS3/E3 Interval Table contains various statistics collected by each DS3/E3 Interface over the previous 24 hours of operation. The past 24 hours are broken into 96 completed 15 minute intervals. Each row in this table represents one such interval (identified by dsx3IntervalNumber) and for one specific interface (identifed by dsx3IntervalIndex).")
_Dsx3IntervalEntry_Object = MibTableRow
dsx3IntervalEntry = _Dsx3IntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1)
)
dsx3IntervalEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3IntervalIndex"),
    (0, "DS3-MIB", "dsx3IntervalNumber"),
)
if mibBuilder.loadTexts:
    dsx3IntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalEntry.setDescription("An entry in the DS3/E3 Interval table.")
_Dsx3IntervalIndex_Type = InterfaceIndex
_Dsx3IntervalIndex_Object = MibTableColumn
dsx3IntervalIndex = _Dsx3IntervalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 1),
    _Dsx3IntervalIndex_Type()
)
dsx3IntervalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalIndex.setDescription("The index value which uniquely identifies the DS3/E3 interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value an dsx3LineIndex object instance.")


class _Dsx3IntervalNumber_Type(Integer32):
    """Custom type dsx3IntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_Dsx3IntervalNumber_Type.__name__ = "Integer32"
_Dsx3IntervalNumber_Object = MibTableColumn
dsx3IntervalNumber = _Dsx3IntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 2),
    _Dsx3IntervalNumber_Type()
)
dsx3IntervalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalNumber.setDescription("A number between 1 and 96, where 1 is the most recently completed 15 minute interval and 96 is the 15 minutes interval completed 23 hours and 45 minutes prior to interval 1.")
_Dsx3IntervalPESs_Type = PerfIntervalCount
_Dsx3IntervalPESs_Object = MibTableColumn
dsx3IntervalPESs = _Dsx3IntervalPESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 3),
    _Dsx3IntervalPESs_Type()
)
dsx3IntervalPESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalPESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalPESs.setDescription("The counter associated with the number of P-bit Errored Seconds.")
_Dsx3IntervalPSESs_Type = PerfIntervalCount
_Dsx3IntervalPSESs_Object = MibTableColumn
dsx3IntervalPSESs = _Dsx3IntervalPSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 4),
    _Dsx3IntervalPSESs_Type()
)
dsx3IntervalPSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalPSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalPSESs.setDescription("The counter associated with the number of P-bit Severely Errored Seconds.")
_Dsx3IntervalSEFSs_Type = PerfIntervalCount
_Dsx3IntervalSEFSs_Object = MibTableColumn
dsx3IntervalSEFSs = _Dsx3IntervalSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 5),
    _Dsx3IntervalSEFSs_Type()
)
dsx3IntervalSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalSEFSs.setDescription("The counter associated with the number of Severely Errored Framing Seconds.")
_Dsx3IntervalUASs_Type = PerfIntervalCount
_Dsx3IntervalUASs_Object = MibTableColumn
dsx3IntervalUASs = _Dsx3IntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 6),
    _Dsx3IntervalUASs_Type()
)
dsx3IntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalUASs.setDescription("The counter associated with the number of Unavailable Seconds. This object may decrease if the occurance of unavailable seconds occurs across an inteval boundary.")
_Dsx3IntervalLCVs_Type = PerfIntervalCount
_Dsx3IntervalLCVs_Object = MibTableColumn
dsx3IntervalLCVs = _Dsx3IntervalLCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 7),
    _Dsx3IntervalLCVs_Type()
)
dsx3IntervalLCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalLCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalLCVs.setDescription("The counter associated with the number of Line Coding Violations.")
_Dsx3IntervalPCVs_Type = PerfIntervalCount
_Dsx3IntervalPCVs_Object = MibTableColumn
dsx3IntervalPCVs = _Dsx3IntervalPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 8),
    _Dsx3IntervalPCVs_Type()
)
dsx3IntervalPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalPCVs.setDescription("The counter associated with the number of P-bit Coding Violations.")
_Dsx3IntervalLESs_Type = PerfIntervalCount
_Dsx3IntervalLESs_Object = MibTableColumn
dsx3IntervalLESs = _Dsx3IntervalLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 9),
    _Dsx3IntervalLESs_Type()
)
dsx3IntervalLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalLESs.setDescription("The number of Line Errored Seconds (BPVs or illegal zero sequences).")
_Dsx3IntervalCCVs_Type = PerfIntervalCount
_Dsx3IntervalCCVs_Object = MibTableColumn
dsx3IntervalCCVs = _Dsx3IntervalCCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 10),
    _Dsx3IntervalCCVs_Type()
)
dsx3IntervalCCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalCCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalCCVs.setDescription("The number of C-bit Coding Violations.")
_Dsx3IntervalCESs_Type = PerfIntervalCount
_Dsx3IntervalCESs_Object = MibTableColumn
dsx3IntervalCESs = _Dsx3IntervalCESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 11),
    _Dsx3IntervalCESs_Type()
)
dsx3IntervalCESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalCESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalCESs.setDescription("The number of C-bit Errored Seconds.")
_Dsx3IntervalCSESs_Type = PerfIntervalCount
_Dsx3IntervalCSESs_Object = MibTableColumn
dsx3IntervalCSESs = _Dsx3IntervalCSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 12),
    _Dsx3IntervalCSESs_Type()
)
dsx3IntervalCSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalCSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalCSESs.setDescription("The number of C-bit Severely Errored Seconds.")
_Dsx3IntervalValidData_Type = TruthValue
_Dsx3IntervalValidData_Object = MibTableColumn
dsx3IntervalValidData = _Dsx3IntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 7, 1, 13),
    _Dsx3IntervalValidData_Type()
)
dsx3IntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3IntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    dsx3IntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_Dsx3TotalTable_Object = MibTable
dsx3TotalTable = _Dsx3TotalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8)
)
if mibBuilder.loadTexts:
    dsx3TotalTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalTable.setDescription("The DS3/E3 Total Table contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval.")
_Dsx3TotalEntry_Object = MibTableRow
dsx3TotalEntry = _Dsx3TotalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1)
)
dsx3TotalEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3TotalIndex"),
)
if mibBuilder.loadTexts:
    dsx3TotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalEntry.setDescription("An entry in the DS3/E3 Total table.")
_Dsx3TotalIndex_Type = InterfaceIndex
_Dsx3TotalIndex_Object = MibTableColumn
dsx3TotalIndex = _Dsx3TotalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 1),
    _Dsx3TotalIndex_Type()
)
dsx3TotalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalIndex.setDescription("The index value which uniquely identifies the DS3/E3 interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value an dsx3LineIndex object instance.")
_Dsx3TotalPESs_Type = PerfTotalCount
_Dsx3TotalPESs_Object = MibTableColumn
dsx3TotalPESs = _Dsx3TotalPESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 2),
    _Dsx3TotalPESs_Type()
)
dsx3TotalPESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalPESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalPESs.setDescription("The counter associated with the number of P-bit Errored Seconds, encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalPSESs_Type = PerfTotalCount
_Dsx3TotalPSESs_Object = MibTableColumn
dsx3TotalPSESs = _Dsx3TotalPSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 3),
    _Dsx3TotalPSESs_Type()
)
dsx3TotalPSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalPSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalPSESs.setDescription("The counter associated with the number of P-bit Severely Errored Seconds, encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalSEFSs_Type = PerfTotalCount
_Dsx3TotalSEFSs_Object = MibTableColumn
dsx3TotalSEFSs = _Dsx3TotalSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 4),
    _Dsx3TotalSEFSs_Type()
)
dsx3TotalSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalSEFSs.setDescription("The counter associated with the number of Severely Errored Framing Seconds, encountered by a DS3/E3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalUASs_Type = PerfTotalCount
_Dsx3TotalUASs_Object = MibTableColumn
dsx3TotalUASs = _Dsx3TotalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 5),
    _Dsx3TotalUASs_Type()
)
dsx3TotalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalUASs.setDescription("The counter associated with the number of Unavailable Seconds, encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalLCVs_Type = PerfTotalCount
_Dsx3TotalLCVs_Object = MibTableColumn
dsx3TotalLCVs = _Dsx3TotalLCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 6),
    _Dsx3TotalLCVs_Type()
)
dsx3TotalLCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalLCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalLCVs.setDescription("The counter associated with the number of Line Coding Violations encountered by a DS3/E3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalPCVs_Type = PerfTotalCount
_Dsx3TotalPCVs_Object = MibTableColumn
dsx3TotalPCVs = _Dsx3TotalPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 7),
    _Dsx3TotalPCVs_Type()
)
dsx3TotalPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalPCVs.setDescription("The counter associated with the number of P-bit Coding Violations, encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalLESs_Type = PerfTotalCount
_Dsx3TotalLESs_Object = MibTableColumn
dsx3TotalLESs = _Dsx3TotalLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 8),
    _Dsx3TotalLESs_Type()
)
dsx3TotalLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalLESs.setDescription("The number of Line Errored Seconds (BPVs or illegal zero sequences) encountered by a DS3/E3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalCCVs_Type = PerfTotalCount
_Dsx3TotalCCVs_Object = MibTableColumn
dsx3TotalCCVs = _Dsx3TotalCCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 9),
    _Dsx3TotalCCVs_Type()
)
dsx3TotalCCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalCCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalCCVs.setDescription("The number of C-bit Coding Violations encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalCESs_Type = PerfTotalCount
_Dsx3TotalCESs_Object = MibTableColumn
dsx3TotalCESs = _Dsx3TotalCESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 10),
    _Dsx3TotalCESs_Type()
)
dsx3TotalCESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalCESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalCESs.setDescription("The number of C-bit Errored Seconds encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3TotalCSESs_Type = PerfTotalCount
_Dsx3TotalCSESs_Object = MibTableColumn
dsx3TotalCSESs = _Dsx3TotalCSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 8, 1, 11),
    _Dsx3TotalCSESs_Type()
)
dsx3TotalCSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3TotalCSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3TotalCSESs.setDescription("The number of C-bit Severely Errored Seconds encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3FarEndConfigTable_Object = MibTable
dsx3FarEndConfigTable = _Dsx3FarEndConfigTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 9)
)
if mibBuilder.loadTexts:
    dsx3FarEndConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndConfigTable.setDescription("The DS3 Far End Configuration Table contains configuration information reported in the C-bits from the remote end.")
_Dsx3FarEndConfigEntry_Object = MibTableRow
dsx3FarEndConfigEntry = _Dsx3FarEndConfigEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 9, 1)
)
dsx3FarEndConfigEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3FarEndLineIndex"),
)
if mibBuilder.loadTexts:
    dsx3FarEndConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndConfigEntry.setDescription("An entry in the DS3 Far End Configuration table.")
_Dsx3FarEndLineIndex_Type = InterfaceIndex
_Dsx3FarEndLineIndex_Object = MibTableColumn
dsx3FarEndLineIndex = _Dsx3FarEndLineIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 9, 1, 1),
    _Dsx3FarEndLineIndex_Type()
)
dsx3FarEndLineIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndLineIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndLineIndex.setDescription("The index value which uniquely identifies the DS3 interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value an dsx3LineIndex object instance.")


class _Dsx3FarEndEquipCode_Type(DisplayString):
    """Custom type dsx3FarEndEquipCode based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 10),
    )


_Dsx3FarEndEquipCode_Type.__name__ = "DisplayString"
_Dsx3FarEndEquipCode_Object = MibTableColumn
dsx3FarEndEquipCode = _Dsx3FarEndEquipCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 9, 1, 2),
    _Dsx3FarEndEquipCode_Type()
)
dsx3FarEndEquipCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3FarEndEquipCode.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndEquipCode.setDescription("This is the Far End Equipment Identification code that describes the specific piece of equipment. It is sent within the Path Identification Message.")


class _Dsx3FarEndLocationIDCode_Type(DisplayString):
    """Custom type dsx3FarEndLocationIDCode based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 11),
    )


_Dsx3FarEndLocationIDCode_Type.__name__ = "DisplayString"
_Dsx3FarEndLocationIDCode_Object = MibTableColumn
dsx3FarEndLocationIDCode = _Dsx3FarEndLocationIDCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 9, 1, 3),
    _Dsx3FarEndLocationIDCode_Type()
)
dsx3FarEndLocationIDCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3FarEndLocationIDCode.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndLocationIDCode.setDescription("This is the Far End Location Identification code that describes the specific location of the equipment. It is sent within the Path Identification Message.")


class _Dsx3FarEndFrameIDCode_Type(DisplayString):
    """Custom type dsx3FarEndFrameIDCode based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 10),
    )


_Dsx3FarEndFrameIDCode_Type.__name__ = "DisplayString"
_Dsx3FarEndFrameIDCode_Object = MibTableColumn
dsx3FarEndFrameIDCode = _Dsx3FarEndFrameIDCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 9, 1, 4),
    _Dsx3FarEndFrameIDCode_Type()
)
dsx3FarEndFrameIDCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3FarEndFrameIDCode.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndFrameIDCode.setDescription("This is the Far End Frame Identification code that identifies where the equipment is located within a building at a given location. It is sent within the Path Identification Message.")


class _Dsx3FarEndUnitCode_Type(DisplayString):
    """Custom type dsx3FarEndUnitCode based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 6),
    )


_Dsx3FarEndUnitCode_Type.__name__ = "DisplayString"
_Dsx3FarEndUnitCode_Object = MibTableColumn
dsx3FarEndUnitCode = _Dsx3FarEndUnitCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 9, 1, 5),
    _Dsx3FarEndUnitCode_Type()
)
dsx3FarEndUnitCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3FarEndUnitCode.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndUnitCode.setDescription("This is the Far End code that identifies the equipment location within a bay. It is sent within the Path Identification Message.")


class _Dsx3FarEndFacilityIDCode_Type(DisplayString):
    """Custom type dsx3FarEndFacilityIDCode based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 38),
    )


_Dsx3FarEndFacilityIDCode_Type.__name__ = "DisplayString"
_Dsx3FarEndFacilityIDCode_Object = MibTableColumn
dsx3FarEndFacilityIDCode = _Dsx3FarEndFacilityIDCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 9, 1, 6),
    _Dsx3FarEndFacilityIDCode_Type()
)
dsx3FarEndFacilityIDCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3FarEndFacilityIDCode.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndFacilityIDCode.setDescription("This code identifies a specific Far End DS3 path. It is sent within the Path Identification Message.")
_Dsx3FarEndCurrentTable_Object = MibTable
dsx3FarEndCurrentTable = _Dsx3FarEndCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10)
)
if mibBuilder.loadTexts:
    dsx3FarEndCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentTable.setDescription("The DS3 Far End Current table contains various statistics being collected for the current 15 minute interval. The statistics are collected from the far end block error code within the C- bits.")
_Dsx3FarEndCurrentEntry_Object = MibTableRow
dsx3FarEndCurrentEntry = _Dsx3FarEndCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1)
)
dsx3FarEndCurrentEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3FarEndCurrentIndex"),
)
if mibBuilder.loadTexts:
    dsx3FarEndCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentEntry.setDescription("An entry in the DS3 Far End Current table.")
_Dsx3FarEndCurrentIndex_Type = InterfaceIndex
_Dsx3FarEndCurrentIndex_Object = MibTableColumn
dsx3FarEndCurrentIndex = _Dsx3FarEndCurrentIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1, 1),
    _Dsx3FarEndCurrentIndex_Type()
)
dsx3FarEndCurrentIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentIndex.setDescription("The index value which uniquely identifies the DS3 interface to which this entry is applicable. The interface identified by a particular value of this index is identical to the interface identified by the same value of dsx3LineIndex.")


class _Dsx3FarEndTimeElapsed_Type(Integer32):
    """Custom type dsx3FarEndTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_Dsx3FarEndTimeElapsed_Type.__name__ = "Integer32"
_Dsx3FarEndTimeElapsed_Object = MibTableColumn
dsx3FarEndTimeElapsed = _Dsx3FarEndTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1, 2),
    _Dsx3FarEndTimeElapsed_Type()
)
dsx3FarEndTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndTimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the far end current error-measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _Dsx3FarEndValidIntervals_Type(Integer32):
    """Custom type dsx3FarEndValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Dsx3FarEndValidIntervals_Type.__name__ = "Integer32"
_Dsx3FarEndValidIntervals_Object = MibTableColumn
dsx3FarEndValidIntervals = _Dsx3FarEndValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1, 3),
    _Dsx3FarEndValidIntervals_Type()
)
dsx3FarEndValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndValidIntervals.setDescription("The number of previous far end intervals for which data was collected. The value will be 96 unless the interface was brought online within the last 24 hours, in which case the value will be the number of complete 15 minute far end intervals since the interface has been online.")
_Dsx3FarEndCurrentCESs_Type = PerfCurrentCount
_Dsx3FarEndCurrentCESs_Object = MibTableColumn
dsx3FarEndCurrentCESs = _Dsx3FarEndCurrentCESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1, 4),
    _Dsx3FarEndCurrentCESs_Type()
)
dsx3FarEndCurrentCESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentCESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentCESs.setDescription("The counter associated with the number of Far Far End C-bit Errored Seconds.")
_Dsx3FarEndCurrentCSESs_Type = PerfCurrentCount
_Dsx3FarEndCurrentCSESs_Object = MibTableColumn
dsx3FarEndCurrentCSESs = _Dsx3FarEndCurrentCSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1, 5),
    _Dsx3FarEndCurrentCSESs_Type()
)
dsx3FarEndCurrentCSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentCSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentCSESs.setDescription("The counter associated with the number of Far End C-bit Severely Errored Seconds.")
_Dsx3FarEndCurrentCCVs_Type = PerfCurrentCount
_Dsx3FarEndCurrentCCVs_Object = MibTableColumn
dsx3FarEndCurrentCCVs = _Dsx3FarEndCurrentCCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1, 6),
    _Dsx3FarEndCurrentCCVs_Type()
)
dsx3FarEndCurrentCCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentCCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentCCVs.setDescription("The counter associated with the number of Far End C-bit Coding Violations reported via the far end block error count.")
_Dsx3FarEndCurrentUASs_Type = PerfCurrentCount
_Dsx3FarEndCurrentUASs_Object = MibTableColumn
dsx3FarEndCurrentUASs = _Dsx3FarEndCurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1, 7),
    _Dsx3FarEndCurrentUASs_Type()
)
dsx3FarEndCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndCurrentUASs.setDescription("The counter associated with the number of Far End unavailable seconds.")


class _Dsx3FarEndInvalidIntervals_Type(Integer32):
    """Custom type dsx3FarEndInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Dsx3FarEndInvalidIntervals_Type.__name__ = "Integer32"
_Dsx3FarEndInvalidIntervals_Object = MibTableColumn
dsx3FarEndInvalidIntervals = _Dsx3FarEndInvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 10, 1, 8),
    _Dsx3FarEndInvalidIntervals_Type()
)
dsx3FarEndInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndInvalidIntervals.setDescription("The number of intervals in the range from 0 to dsx3FarEndValidIntervals for which no data is available. This object will typically be zero except in cases where the data for some intervals are not available (e.g., in proxy situations).")
_Dsx3FarEndIntervalTable_Object = MibTable
dsx3FarEndIntervalTable = _Dsx3FarEndIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11)
)
if mibBuilder.loadTexts:
    dsx3FarEndIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalTable.setDescription("The DS3 Far End Interval Table contains various statistics collected by each DS3 interface over the previous 24 hours of operation. The past 24 hours are broken into 96 completed 15 minute intervals.")
_Dsx3FarEndIntervalEntry_Object = MibTableRow
dsx3FarEndIntervalEntry = _Dsx3FarEndIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11, 1)
)
dsx3FarEndIntervalEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3FarEndIntervalIndex"),
    (0, "DS3-MIB", "dsx3FarEndIntervalNumber"),
)
if mibBuilder.loadTexts:
    dsx3FarEndIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalEntry.setDescription("An entry in the DS3 Far End Interval table.")
_Dsx3FarEndIntervalIndex_Type = InterfaceIndex
_Dsx3FarEndIntervalIndex_Object = MibTableColumn
dsx3FarEndIntervalIndex = _Dsx3FarEndIntervalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11, 1, 1),
    _Dsx3FarEndIntervalIndex_Type()
)
dsx3FarEndIntervalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalIndex.setDescription("The index value which uniquely identifies the DS3 interface to which this entry is applicable. The interface identified by a particular value of this index is identical to the interface identified by the same value of dsx3LineIndex.")


class _Dsx3FarEndIntervalNumber_Type(Integer32):
    """Custom type dsx3FarEndIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_Dsx3FarEndIntervalNumber_Type.__name__ = "Integer32"
_Dsx3FarEndIntervalNumber_Object = MibTableColumn
dsx3FarEndIntervalNumber = _Dsx3FarEndIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11, 1, 2),
    _Dsx3FarEndIntervalNumber_Type()
)
dsx3FarEndIntervalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalNumber.setDescription("A number between 1 and 96, where 1 is the most recently completed 15 minute interval and 96 is the 15 minutes interval completed 23 hours and 45 minutes prior to interval 1.")
_Dsx3FarEndIntervalCESs_Type = PerfIntervalCount
_Dsx3FarEndIntervalCESs_Object = MibTableColumn
dsx3FarEndIntervalCESs = _Dsx3FarEndIntervalCESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11, 1, 3),
    _Dsx3FarEndIntervalCESs_Type()
)
dsx3FarEndIntervalCESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalCESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalCESs.setDescription("The counter associated with the number of Far End C-bit Errored Seconds encountered by a DS3 interface in one of the previous 96, individual 15 minute, intervals. In the case where the agent is a proxy and data is not available, return noSuchInstance.")
_Dsx3FarEndIntervalCSESs_Type = PerfIntervalCount
_Dsx3FarEndIntervalCSESs_Object = MibTableColumn
dsx3FarEndIntervalCSESs = _Dsx3FarEndIntervalCSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11, 1, 4),
    _Dsx3FarEndIntervalCSESs_Type()
)
dsx3FarEndIntervalCSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalCSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalCSESs.setDescription("The counter associated with the number of Far End C-bit Severely Errored Seconds.")
_Dsx3FarEndIntervalCCVs_Type = PerfIntervalCount
_Dsx3FarEndIntervalCCVs_Object = MibTableColumn
dsx3FarEndIntervalCCVs = _Dsx3FarEndIntervalCCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11, 1, 5),
    _Dsx3FarEndIntervalCCVs_Type()
)
dsx3FarEndIntervalCCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalCCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalCCVs.setDescription("The counter associated with the number of Far End C-bit Coding Violations reported via the far end block error count.")
_Dsx3FarEndIntervalUASs_Type = PerfIntervalCount
_Dsx3FarEndIntervalUASs_Object = MibTableColumn
dsx3FarEndIntervalUASs = _Dsx3FarEndIntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11, 1, 6),
    _Dsx3FarEndIntervalUASs_Type()
)
dsx3FarEndIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalUASs.setDescription("The counter associated with the number of Far End unavailable seconds.")
_Dsx3FarEndIntervalValidData_Type = TruthValue
_Dsx3FarEndIntervalValidData_Object = MibTableColumn
dsx3FarEndIntervalValidData = _Dsx3FarEndIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 11, 1, 7),
    _Dsx3FarEndIntervalValidData_Type()
)
dsx3FarEndIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_Dsx3FarEndTotalTable_Object = MibTable
dsx3FarEndTotalTable = _Dsx3FarEndTotalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 12)
)
if mibBuilder.loadTexts:
    dsx3FarEndTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndTotalTable.setDescription("The DS3 Far End Total Table contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval.")
_Dsx3FarEndTotalEntry_Object = MibTableRow
dsx3FarEndTotalEntry = _Dsx3FarEndTotalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 12, 1)
)
dsx3FarEndTotalEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3FarEndTotalIndex"),
)
if mibBuilder.loadTexts:
    dsx3FarEndTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndTotalEntry.setDescription("An entry in the DS3 Far End Total table.")
_Dsx3FarEndTotalIndex_Type = InterfaceIndex
_Dsx3FarEndTotalIndex_Object = MibTableColumn
dsx3FarEndTotalIndex = _Dsx3FarEndTotalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 12, 1, 1),
    _Dsx3FarEndTotalIndex_Type()
)
dsx3FarEndTotalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndTotalIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndTotalIndex.setDescription("The index value which uniquely identifies the DS3 interface to which this entry is applicable. The interface identified by a particular value of this index is identical to the interface identified by the same value of dsx3LineIndex.")
_Dsx3FarEndTotalCESs_Type = PerfTotalCount
_Dsx3FarEndTotalCESs_Object = MibTableColumn
dsx3FarEndTotalCESs = _Dsx3FarEndTotalCESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 12, 1, 2),
    _Dsx3FarEndTotalCESs_Type()
)
dsx3FarEndTotalCESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndTotalCESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndTotalCESs.setDescription("The counter associated with the number of Far End C-bit Errored Seconds encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3FarEndTotalCSESs_Type = PerfTotalCount
_Dsx3FarEndTotalCSESs_Object = MibTableColumn
dsx3FarEndTotalCSESs = _Dsx3FarEndTotalCSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 12, 1, 3),
    _Dsx3FarEndTotalCSESs_Type()
)
dsx3FarEndTotalCSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndTotalCSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndTotalCSESs.setDescription("The counter associated with the number of Far End C-bit Severely Errored Seconds encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3FarEndTotalCCVs_Type = PerfTotalCount
_Dsx3FarEndTotalCCVs_Object = MibTableColumn
dsx3FarEndTotalCCVs = _Dsx3FarEndTotalCCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 12, 1, 4),
    _Dsx3FarEndTotalCCVs_Type()
)
dsx3FarEndTotalCCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndTotalCCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndTotalCCVs.setDescription("The counter associated with the number of Far End C-bit Coding Violations reported via the far end block error count encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3FarEndTotalUASs_Type = PerfTotalCount
_Dsx3FarEndTotalUASs_Object = MibTableColumn
dsx3FarEndTotalUASs = _Dsx3FarEndTotalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 12, 1, 5),
    _Dsx3FarEndTotalUASs_Type()
)
dsx3FarEndTotalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FarEndTotalUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx3FarEndTotalUASs.setDescription("The counter associated with the number of Far End unavailable seconds encountered by a DS3 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx3FracTable_Object = MibTable
dsx3FracTable = _Dsx3FracTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 13)
)
if mibBuilder.loadTexts:
    dsx3FracTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx3FracTable.setDescription("This table is deprecated in favour of using ifStackTable. Implementation of this table was optional. It was designed for those systems dividing a DS3/E3 into channels containing different data streams that are of local interest. The DS3/E3 fractional table identifies which DS3/E3 channels associated with a CSU are being used to support a logical interface, i.e., an entry in the interfaces table from the Internet- standard MIB. For example, consider a DS3 device with 4 high speed links carrying router traffic, a feed for voice, a feed for video, and a synchronous channel for a non-routed protocol. We might describe the allocation of channels, in the dsx3FracTable, as follows: dsx3FracIfIndex.2. 1 = 3 dsx3FracIfIndex.2.15 = 4 dsx3FracIfIndex.2. 2 = 3 dsx3FracIfIndex.2.16 = 6 dsx3FracIfIndex.2. 3 = 3 dsx3FracIfIndex.2.17 = 6 dsx3FracIfIndex.2. 4 = 3 dsx3FracIfIndex.2.18 = 6 dsx3FracIfIndex.2. 5 = 3 dsx3FracIfIndex.2.19 = 6 dsx3FracIfIndex.2. 6 = 3 dsx3FracIfIndex.2.20 = 6 dsx3FracIfIndex.2. 7 = 4 dsx3FracIfIndex.2.21 = 6 dsx3FracIfIndex.2. 8 = 4 dsx3FracIfIndex.2.22 = 6 dsx3FracIfIndex.2. 9 = 4 dsx3FracIfIndex.2.23 = 6 dsx3FracIfIndex.2.10 = 4 dsx3FracIfIndex.2.24 = 6 dsx3FracIfIndex.2.11 = 4 dsx3FracIfIndex.2.25 = 6 dsx3FracIfIndex.2.12 = 5 dsx3FracIfIndex.2.26 = 6 dsx3FracIfIndex.2.13 = 5 dsx3FracIfIndex.2.27 = 6 dsx3FracIfIndex.2.14 = 5 dsx3FracIfIndex.2.28 = 6 For dsx3M23, dsx3 SYNTRAN, dsx3CbitParity, and dsx3ClearChannel there are 28 legal channels, numbered 1 throug h 28. For e3Framed there are 16 legal channels, numbered 1 through 16. The channels (1..16) correspond directly to the equivalently numbered time-slots.")
_Dsx3FracEntry_Object = MibTableRow
dsx3FracEntry = _Dsx3FracEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 13, 1)
)
dsx3FracEntry.setIndexNames(
    (0, "DS3-MIB", "dsx3FracIndex"),
    (0, "DS3-MIB", "dsx3FracNumber"),
)
if mibBuilder.loadTexts:
    dsx3FracEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx3FracEntry.setDescription("An entry in the DS3 Fractional table.")


class _Dsx3FracIndex_Type(Integer32):
    """Custom type dsx3FracIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Dsx3FracIndex_Type.__name__ = "Integer32"
_Dsx3FracIndex_Object = MibTableColumn
dsx3FracIndex = _Dsx3FracIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 13, 1, 1),
    _Dsx3FracIndex_Type()
)
dsx3FracIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FracIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx3FracIndex.setDescription("The index value which uniquely identifies the DS3 interface to which this entry is applicable The interface identified by a particular value of this index is the same interface as identified by the same value an dsx3LineIndex object instance.")


class _Dsx3FracNumber_Type(Integer32):
    """Custom type dsx3FracNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_Dsx3FracNumber_Type.__name__ = "Integer32"
_Dsx3FracNumber_Object = MibTableColumn
dsx3FracNumber = _Dsx3FracNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 13, 1, 2),
    _Dsx3FracNumber_Type()
)
dsx3FracNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3FracNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx3FracNumber.setDescription("The channel number for this entry.")


class _Dsx3FracIfIndex_Type(Integer32):
    """Custom type dsx3FracIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Dsx3FracIfIndex_Type.__name__ = "Integer32"
_Dsx3FracIfIndex_Object = MibTableColumn
dsx3FracIfIndex = _Dsx3FracIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 30, 13, 1, 3),
    _Dsx3FracIfIndex_Type()
)
dsx3FracIfIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3FracIfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx3FracIfIndex.setDescription("An index value that uniquely identifies an interface. The interface identified by a particular value of this index is the same interface as identified by the same value an ifIndex object instance. If no interface is currently using a channel, the value should be zero. If a single interface occupies more than one time slot, that ifIndex value will be found in multiple time slots.")
_Ds3Conformance_ObjectIdentity = ObjectIdentity
ds3Conformance = _Ds3Conformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 30, 14)
)
_Ds3Groups_ObjectIdentity = ObjectIdentity
ds3Groups = _Ds3Groups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 30, 14, 1)
)
_Ds3Compliances_ObjectIdentity = ObjectIdentity
ds3Compliances = _Ds3Compliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 30, 14, 2)
)
_Ds3Traps_ObjectIdentity = ObjectIdentity
ds3Traps = _Ds3Traps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 30, 15)
)

# Managed Objects groups

ds3NearEndConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 30, 14, 1, 1)
)
ds3NearEndConfigGroup.setObjects(
      *(("DS3-MIB", "dsx3LineIndex"),
        ("DS3-MIB", "dsx3TimeElapsed"),
        ("DS3-MIB", "dsx3ValidIntervals"),
        ("DS3-MIB", "dsx3LineType"),
        ("DS3-MIB", "dsx3LineCoding"),
        ("DS3-MIB", "dsx3SendCode"),
        ("DS3-MIB", "dsx3CircuitIdentifier"),
        ("DS3-MIB", "dsx3LoopbackConfig"),
        ("DS3-MIB", "dsx3LineStatus"),
        ("DS3-MIB", "dsx3TransmitClockSource"),
        ("DS3-MIB", "dsx3InvalidIntervals"),
        ("DS3-MIB", "dsx3LineLength"),
        ("DS3-MIB", "dsx3LoopbackStatus"),
        ("DS3-MIB", "dsx3Channelization"),
        ("DS3-MIB", "dsx3Ds1ForRemoteLoop"))
)
if mibBuilder.loadTexts:
    ds3NearEndConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds3NearEndConfigGroup.setDescription("A collection of objects providing configuration information applicable to all DS3/E3 interfaces.")

ds3NearEndStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 30, 14, 1, 2)
)
ds3NearEndStatisticsGroup.setObjects(
      *(("DS3-MIB", "dsx3CurrentIndex"),
        ("DS3-MIB", "dsx3CurrentPESs"),
        ("DS3-MIB", "dsx3CurrentPSESs"),
        ("DS3-MIB", "dsx3CurrentSEFSs"),
        ("DS3-MIB", "dsx3CurrentUASs"),
        ("DS3-MIB", "dsx3CurrentLCVs"),
        ("DS3-MIB", "dsx3CurrentPCVs"),
        ("DS3-MIB", "dsx3CurrentLESs"),
        ("DS3-MIB", "dsx3CurrentCCVs"),
        ("DS3-MIB", "dsx3CurrentCESs"),
        ("DS3-MIB", "dsx3CurrentCSESs"),
        ("DS3-MIB", "dsx3IntervalIndex"),
        ("DS3-MIB", "dsx3IntervalNumber"),
        ("DS3-MIB", "dsx3IntervalPESs"),
        ("DS3-MIB", "dsx3IntervalPSESs"),
        ("DS3-MIB", "dsx3IntervalSEFSs"),
        ("DS3-MIB", "dsx3IntervalUASs"),
        ("DS3-MIB", "dsx3IntervalLCVs"),
        ("DS3-MIB", "dsx3IntervalPCVs"),
        ("DS3-MIB", "dsx3IntervalLESs"),
        ("DS3-MIB", "dsx3IntervalCCVs"),
        ("DS3-MIB", "dsx3IntervalCESs"),
        ("DS3-MIB", "dsx3IntervalCSESs"),
        ("DS3-MIB", "dsx3IntervalValidData"),
        ("DS3-MIB", "dsx3TotalIndex"),
        ("DS3-MIB", "dsx3TotalPESs"),
        ("DS3-MIB", "dsx3TotalPSESs"),
        ("DS3-MIB", "dsx3TotalSEFSs"),
        ("DS3-MIB", "dsx3TotalUASs"),
        ("DS3-MIB", "dsx3TotalLCVs"),
        ("DS3-MIB", "dsx3TotalPCVs"),
        ("DS3-MIB", "dsx3TotalLESs"),
        ("DS3-MIB", "dsx3TotalCCVs"),
        ("DS3-MIB", "dsx3TotalCESs"),
        ("DS3-MIB", "dsx3TotalCSESs"))
)
if mibBuilder.loadTexts:
    ds3NearEndStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds3NearEndStatisticsGroup.setDescription("A collection of objects providing statistics information applicable to all DS3/E3 interfaces.")

ds3FarEndGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 30, 14, 1, 3)
)
ds3FarEndGroup.setObjects(
      *(("DS3-MIB", "dsx3FarEndLineIndex"),
        ("DS3-MIB", "dsx3FarEndEquipCode"),
        ("DS3-MIB", "dsx3FarEndLocationIDCode"),
        ("DS3-MIB", "dsx3FarEndFrameIDCode"),
        ("DS3-MIB", "dsx3FarEndUnitCode"),
        ("DS3-MIB", "dsx3FarEndFacilityIDCode"),
        ("DS3-MIB", "dsx3FarEndCurrentIndex"),
        ("DS3-MIB", "dsx3FarEndTimeElapsed"),
        ("DS3-MIB", "dsx3FarEndValidIntervals"),
        ("DS3-MIB", "dsx3FarEndCurrentCESs"),
        ("DS3-MIB", "dsx3FarEndCurrentCSESs"),
        ("DS3-MIB", "dsx3FarEndCurrentCCVs"),
        ("DS3-MIB", "dsx3FarEndCurrentUASs"),
        ("DS3-MIB", "dsx3FarEndInvalidIntervals"),
        ("DS3-MIB", "dsx3FarEndIntervalIndex"),
        ("DS3-MIB", "dsx3FarEndIntervalNumber"),
        ("DS3-MIB", "dsx3FarEndIntervalCESs"),
        ("DS3-MIB", "dsx3FarEndIntervalCSESs"),
        ("DS3-MIB", "dsx3FarEndIntervalCCVs"),
        ("DS3-MIB", "dsx3FarEndIntervalUASs"),
        ("DS3-MIB", "dsx3FarEndIntervalValidData"),
        ("DS3-MIB", "dsx3FarEndTotalIndex"),
        ("DS3-MIB", "dsx3FarEndTotalCESs"),
        ("DS3-MIB", "dsx3FarEndTotalCSESs"),
        ("DS3-MIB", "dsx3FarEndTotalCCVs"),
        ("DS3-MIB", "dsx3FarEndTotalUASs"))
)
if mibBuilder.loadTexts:
    ds3FarEndGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds3FarEndGroup.setDescription("A collection of objects providing remote configuration and statistics information applicable to C-bit Parity and SYNTRAN DS3 interfaces.")

ds3DeprecatedGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 30, 14, 1, 4)
)
ds3DeprecatedGroup.setObjects(
      *(("DS3-MIB", "dsx3IfIndex"),
        ("DS3-MIB", "dsx3FracIndex"),
        ("DS3-MIB", "dsx3FracNumber"),
        ("DS3-MIB", "dsx3FracIfIndex"))
)
if mibBuilder.loadTexts:
    ds3DeprecatedGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ds3DeprecatedGroup.setDescription("A collection of obsolete objects that may be implemented for backwards compatibility.")

ds3NearEndOptionalConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 30, 14, 1, 5)
)
ds3NearEndOptionalConfigGroup.setObjects(
      *(("DS3-MIB", "dsx3LineStatusLastChange"),
        ("DS3-MIB", "dsx3LineStatusChangeTrapEnable"))
)
if mibBuilder.loadTexts:
    ds3NearEndOptionalConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds3NearEndOptionalConfigGroup.setDescription("A collection of objects that may be implemented on DS3/E3 interfaces.")


# Notification objects

dsx3LineStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 30, 15, 0, 1)
)
dsx3LineStatusChange.setObjects(
      *(("DS3-MIB", "dsx3LineStatus"),
        ("DS3-MIB", "dsx3LineStatusLastChange"))
)
if mibBuilder.loadTexts:
    dsx3LineStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dsx3LineStatusChange.setDescription("A dsx3LineStatusChange trap is sent when the value of an instance of dsx3LineStatus changes. It can be utilized by an NMS to trigger polls. When the line status change results in a lower level line status change (i.e. ds1), then no traps for the lower level are sent.")


# Notifications groups


# Agent capabilities


# Module compliance

ds3Compliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 30, 14, 2, 1)
)
ds3Compliance.setObjects(
      *(("DS3-MIB", "ds3NearEndConfigGroup"),
        ("DS3-MIB", "ds3NearEndStatisticsGroup"),
        ("DS3-MIB", "ds3FarEndGroup"),
        ("DS3-MIB", "ds3NearEndOptionalConfigGroup"))
)
if mibBuilder.loadTexts:
    ds3Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ds3Compliance.setDescription("The compliance statement for DS3/E3 interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DS3-MIB",
    **{"ds3": ds3,
       "dsx3ConfigTable": dsx3ConfigTable,
       "dsx3ConfigEntry": dsx3ConfigEntry,
       "dsx3LineIndex": dsx3LineIndex,
       "dsx3IfIndex": dsx3IfIndex,
       "dsx3TimeElapsed": dsx3TimeElapsed,
       "dsx3ValidIntervals": dsx3ValidIntervals,
       "dsx3LineType": dsx3LineType,
       "dsx3LineCoding": dsx3LineCoding,
       "dsx3SendCode": dsx3SendCode,
       "dsx3CircuitIdentifier": dsx3CircuitIdentifier,
       "dsx3LoopbackConfig": dsx3LoopbackConfig,
       "dsx3LineStatus": dsx3LineStatus,
       "dsx3TransmitClockSource": dsx3TransmitClockSource,
       "dsx3InvalidIntervals": dsx3InvalidIntervals,
       "dsx3LineLength": dsx3LineLength,
       "dsx3LineStatusLastChange": dsx3LineStatusLastChange,
       "dsx3LineStatusChangeTrapEnable": dsx3LineStatusChangeTrapEnable,
       "dsx3LoopbackStatus": dsx3LoopbackStatus,
       "dsx3Channelization": dsx3Channelization,
       "dsx3Ds1ForRemoteLoop": dsx3Ds1ForRemoteLoop,
       "dsx3CurrentTable": dsx3CurrentTable,
       "dsx3CurrentEntry": dsx3CurrentEntry,
       "dsx3CurrentIndex": dsx3CurrentIndex,
       "dsx3CurrentPESs": dsx3CurrentPESs,
       "dsx3CurrentPSESs": dsx3CurrentPSESs,
       "dsx3CurrentSEFSs": dsx3CurrentSEFSs,
       "dsx3CurrentUASs": dsx3CurrentUASs,
       "dsx3CurrentLCVs": dsx3CurrentLCVs,
       "dsx3CurrentPCVs": dsx3CurrentPCVs,
       "dsx3CurrentLESs": dsx3CurrentLESs,
       "dsx3CurrentCCVs": dsx3CurrentCCVs,
       "dsx3CurrentCESs": dsx3CurrentCESs,
       "dsx3CurrentCSESs": dsx3CurrentCSESs,
       "dsx3IntervalTable": dsx3IntervalTable,
       "dsx3IntervalEntry": dsx3IntervalEntry,
       "dsx3IntervalIndex": dsx3IntervalIndex,
       "dsx3IntervalNumber": dsx3IntervalNumber,
       "dsx3IntervalPESs": dsx3IntervalPESs,
       "dsx3IntervalPSESs": dsx3IntervalPSESs,
       "dsx3IntervalSEFSs": dsx3IntervalSEFSs,
       "dsx3IntervalUASs": dsx3IntervalUASs,
       "dsx3IntervalLCVs": dsx3IntervalLCVs,
       "dsx3IntervalPCVs": dsx3IntervalPCVs,
       "dsx3IntervalLESs": dsx3IntervalLESs,
       "dsx3IntervalCCVs": dsx3IntervalCCVs,
       "dsx3IntervalCESs": dsx3IntervalCESs,
       "dsx3IntervalCSESs": dsx3IntervalCSESs,
       "dsx3IntervalValidData": dsx3IntervalValidData,
       "dsx3TotalTable": dsx3TotalTable,
       "dsx3TotalEntry": dsx3TotalEntry,
       "dsx3TotalIndex": dsx3TotalIndex,
       "dsx3TotalPESs": dsx3TotalPESs,
       "dsx3TotalPSESs": dsx3TotalPSESs,
       "dsx3TotalSEFSs": dsx3TotalSEFSs,
       "dsx3TotalUASs": dsx3TotalUASs,
       "dsx3TotalLCVs": dsx3TotalLCVs,
       "dsx3TotalPCVs": dsx3TotalPCVs,
       "dsx3TotalLESs": dsx3TotalLESs,
       "dsx3TotalCCVs": dsx3TotalCCVs,
       "dsx3TotalCESs": dsx3TotalCESs,
       "dsx3TotalCSESs": dsx3TotalCSESs,
       "dsx3FarEndConfigTable": dsx3FarEndConfigTable,
       "dsx3FarEndConfigEntry": dsx3FarEndConfigEntry,
       "dsx3FarEndLineIndex": dsx3FarEndLineIndex,
       "dsx3FarEndEquipCode": dsx3FarEndEquipCode,
       "dsx3FarEndLocationIDCode": dsx3FarEndLocationIDCode,
       "dsx3FarEndFrameIDCode": dsx3FarEndFrameIDCode,
       "dsx3FarEndUnitCode": dsx3FarEndUnitCode,
       "dsx3FarEndFacilityIDCode": dsx3FarEndFacilityIDCode,
       "dsx3FarEndCurrentTable": dsx3FarEndCurrentTable,
       "dsx3FarEndCurrentEntry": dsx3FarEndCurrentEntry,
       "dsx3FarEndCurrentIndex": dsx3FarEndCurrentIndex,
       "dsx3FarEndTimeElapsed": dsx3FarEndTimeElapsed,
       "dsx3FarEndValidIntervals": dsx3FarEndValidIntervals,
       "dsx3FarEndCurrentCESs": dsx3FarEndCurrentCESs,
       "dsx3FarEndCurrentCSESs": dsx3FarEndCurrentCSESs,
       "dsx3FarEndCurrentCCVs": dsx3FarEndCurrentCCVs,
       "dsx3FarEndCurrentUASs": dsx3FarEndCurrentUASs,
       "dsx3FarEndInvalidIntervals": dsx3FarEndInvalidIntervals,
       "dsx3FarEndIntervalTable": dsx3FarEndIntervalTable,
       "dsx3FarEndIntervalEntry": dsx3FarEndIntervalEntry,
       "dsx3FarEndIntervalIndex": dsx3FarEndIntervalIndex,
       "dsx3FarEndIntervalNumber": dsx3FarEndIntervalNumber,
       "dsx3FarEndIntervalCESs": dsx3FarEndIntervalCESs,
       "dsx3FarEndIntervalCSESs": dsx3FarEndIntervalCSESs,
       "dsx3FarEndIntervalCCVs": dsx3FarEndIntervalCCVs,
       "dsx3FarEndIntervalUASs": dsx3FarEndIntervalUASs,
       "dsx3FarEndIntervalValidData": dsx3FarEndIntervalValidData,
       "dsx3FarEndTotalTable": dsx3FarEndTotalTable,
       "dsx3FarEndTotalEntry": dsx3FarEndTotalEntry,
       "dsx3FarEndTotalIndex": dsx3FarEndTotalIndex,
       "dsx3FarEndTotalCESs": dsx3FarEndTotalCESs,
       "dsx3FarEndTotalCSESs": dsx3FarEndTotalCSESs,
       "dsx3FarEndTotalCCVs": dsx3FarEndTotalCCVs,
       "dsx3FarEndTotalUASs": dsx3FarEndTotalUASs,
       "dsx3FracTable": dsx3FracTable,
       "dsx3FracEntry": dsx3FracEntry,
       "dsx3FracIndex": dsx3FracIndex,
       "dsx3FracNumber": dsx3FracNumber,
       "dsx3FracIfIndex": dsx3FracIfIndex,
       "ds3Conformance": ds3Conformance,
       "ds3Groups": ds3Groups,
       "ds3NearEndConfigGroup": ds3NearEndConfigGroup,
       "ds3NearEndStatisticsGroup": ds3NearEndStatisticsGroup,
       "ds3FarEndGroup": ds3FarEndGroup,
       "ds3DeprecatedGroup": ds3DeprecatedGroup,
       "ds3NearEndOptionalConfigGroup": ds3NearEndOptionalConfigGroup,
       "ds3Compliances": ds3Compliances,
       "ds3Compliance": ds3Compliance,
       "ds3Traps": ds3Traps,
       "dsx3LineStatusChange": dsx3LineStatusChange}
)
