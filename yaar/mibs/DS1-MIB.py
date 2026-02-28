# SNMP MIB module (DS1-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DS1-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:32 2026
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

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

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

ds1 = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 18)
)
if mibBuilder.loadTexts:
    ds1.setLastUpdated("9808011830Z")
if mibBuilder.loadTexts:
    ds1.setOrganization("IETF Trunk MIB Working Group")
if mibBuilder.loadTexts:
    ds1.setContactInfo(" David Fowler Postal: Newbridge Networks Corporation 600 March Road Kanata, Ontario, Canada K2K 2E6 Tel: +1 613 591 3600 Fax: +1 613 599 3667 E-mail: davef@newbridge.com")
if mibBuilder.loadTexts:
    ds1.setDescription("The MIB module to describe DS1, E1, DS2, and E2 interfaces objects.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Dsx1ConfigTable_Object = MibTable
dsx1ConfigTable = _Dsx1ConfigTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6)
)
if mibBuilder.loadTexts:
    dsx1ConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1ConfigTable.setDescription("The DS1 Configuration table.")
_Dsx1ConfigEntry_Object = MibTableRow
dsx1ConfigEntry = _Dsx1ConfigEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1)
)
dsx1ConfigEntry.setIndexNames(
    (0, "DS1-MIB", "dsx1LineIndex"),
)
if mibBuilder.loadTexts:
    dsx1ConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1ConfigEntry.setDescription("An entry in the DS1 Configuration table.")
_Dsx1LineIndex_Type = InterfaceIndex
_Dsx1LineIndex_Object = MibTableColumn
dsx1LineIndex = _Dsx1LineIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 1),
    _Dsx1LineIndex_Type()
)
dsx1LineIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1LineIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LineIndex.setDescription("This object should be made equal to ifIndex. The next paragraph describes its previous usage. Making the object equal to ifIndex allows proper use of ifStackTable and ds0/ds0bundle mibs. Previously, this object is the identifier of a DS1 Interface on a managed device. If there is an ifEntry that is directly associated with this and only this DS1 interface, it should have the same value as ifIndex. Otherwise, number the dsx1LineIndices with an unique identifier following the rules of choosing a number that is greater than ifNumber and numbering the inside interfaces (e.g., equipment side) with even numbers and outside interfaces (e.g, network side) with odd numbers.")
_Dsx1IfIndex_Type = InterfaceIndex
_Dsx1IfIndex_Object = MibTableColumn
dsx1IfIndex = _Dsx1IfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 2),
    _Dsx1IfIndex_Type()
)
dsx1IfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx1IfIndex.setDescription("This value for this object is equal to the value of ifIndex from the Interfaces table of MIB II (RFC 1213).")


class _Dsx1TimeElapsed_Type(Integer32):
    """Custom type dsx1TimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_Dsx1TimeElapsed_Type.__name__ = "Integer32"
_Dsx1TimeElapsed_Object = MibTableColumn
dsx1TimeElapsed = _Dsx1TimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 3),
    _Dsx1TimeElapsed_Type()
)
dsx1TimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the near end current error- measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _Dsx1ValidIntervals_Type(Integer32):
    """Custom type dsx1ValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Dsx1ValidIntervals_Type.__name__ = "Integer32"
_Dsx1ValidIntervals_Object = MibTableColumn
dsx1ValidIntervals = _Dsx1ValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 4),
    _Dsx1ValidIntervals_Type()
)
dsx1ValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1ValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    dsx1ValidIntervals.setDescription("The number of previous near end intervals for which data was collected. The value will be 96 unless the interface was brought online within the last 24 hours, in which case the value will be the number of complete 15 minute near end intervals since the interface has been online. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this interval is the maximum interval number for which data is available.")


class _Dsx1LineType_Type(Integer32):
    """Custom type dsx1LineType based on Integer32"""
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
              11)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("dsx1ESF", 2),
          ("dsx1D4", 3),
          ("dsx1E1", 4),
          ("dsx1E1CRC", 5),
          ("dsx1E1MF", 6),
          ("dsx1E1CRCMF", 7),
          ("dsx1Unframed", 8),
          ("dsx1E1Unframed", 9),
          ("dsx1DS2M12", 10),
          ("dsx2E2", 11))
    )


_Dsx1LineType_Type.__name__ = "Integer32"
_Dsx1LineType_Object = MibTableColumn
dsx1LineType = _Dsx1LineType_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 5),
    _Dsx1LineType_Type()
)
dsx1LineType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1LineType.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LineType.setDescription("This variable indicates the variety of DS1 Line implementing this circuit. The type of circuit affects the number of bits per second that the circuit can reasonably carry, as well as the interpretation of the usage and error statistics. The values, in sequence, describe: TITLE: SPECIFICATION: dsx1ESF Extended SuperFrame DS1 (T1.107) dsx1D4 AT&T D4 format DS1 (T1.107) dsx1E1 ITU-T Recommendation G.704 (Table 4a) dsx1E1-CRC ITU-T Recommendation G.704 (Table 4b) dsxE1-MF G.704 (Table 4a) with TS16 multiframing enabled dsx1E1-CRC-MF G.704 (Table 4b) with TS16 multiframing enabled dsx1Unframed DS1 with No Framing dsx1E1Unframed E1 with No Framing (G.703) dsx1DS2M12 DS2 frame format (T1.107) dsx1E2 E2 frame format (G.704) For clarification, the capacity for each E1 type is as listed below: dsx1E1Unframed - E1, no framing = 32 x 64k = 2048k dsx1E1 or dsx1E1CRC - E1, with framing, no signalling = 31 x 64k = 1984k dsx1E1MF or dsx1E1CRCMF - E1, with framing, signalling = 30 x 64k = 1920k For further information See ITU-T Recomm G.704")


class _Dsx1LineCoding_Type(Integer32):
    """Custom type dsx1LineCoding based on Integer32"""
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
        *(("dsx1JBZS", 1),
          ("dsx1B8ZS", 2),
          ("dsx1HDB3", 3),
          ("dsx1ZBTSI", 4),
          ("dsx1AMI", 5),
          ("other", 6),
          ("dsx1B6ZS", 7))
    )


_Dsx1LineCoding_Type.__name__ = "Integer32"
_Dsx1LineCoding_Object = MibTableColumn
dsx1LineCoding = _Dsx1LineCoding_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 6),
    _Dsx1LineCoding_Type()
)
dsx1LineCoding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1LineCoding.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LineCoding.setDescription("This variable describes the variety of Zero Code Suppression used on this interface, which in turn affects a number of its characteristics. dsx1JBZS refers the Jammed Bit Zero Suppression, in which the AT&T specification of at least one pulse every 8 bit periods is literally implemented by forcing a pulse in bit 8 of each channel. Thus, only seven bits per channel, or 1.344 Mbps, is available for data. dsx1B8ZS refers to the use of a specified pattern of normal bits and bipolar violations which are used to replace a sequence of eight zero bits. ANSI Clear Channels may use dsx1ZBTSI, or Zero Byte Time Slot Interchange. E1 links, with or without CRC, use dsx1HDB3 or dsx1AMI. dsx1AMI refers to a mode wherein no zero code suppression is present and the line encoding does not solve the problem directly. In this application, the higher layer must provide data which meets or exceeds the pulse density requirements, such as inverting HDLC data. dsx1B6ZS refers to the user of a specifed pattern of normal bits and bipolar violations which are used to replace a sequence of six zero bits. Used for DS2.")


class _Dsx1SendCode_Type(Integer32):
    """Custom type dsx1SendCode based on Integer32"""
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
        *(("dsx1SendNoCode", 1),
          ("dsx1SendLineCode", 2),
          ("dsx1SendPayloadCode", 3),
          ("dsx1SendResetCode", 4),
          ("dsx1SendQRS", 5),
          ("dsx1Send511Pattern", 6),
          ("dsx1Send3in24Pattern", 7),
          ("dsx1SendOtherTestPattern", 8))
    )


_Dsx1SendCode_Type.__name__ = "Integer32"
_Dsx1SendCode_Object = MibTableColumn
dsx1SendCode = _Dsx1SendCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 7),
    _Dsx1SendCode_Type()
)
dsx1SendCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1SendCode.setStatus("current")
if mibBuilder.loadTexts:
    dsx1SendCode.setDescription("This variable indicates what type of code is being sent across the DS1 interface by the device. Setting this variable causes the interface to send the code requested. The values mean: dsx1SendNoCode sending looped or normal data dsx1SendLineCode sending a request for a line loopback dsx1SendPayloadCode sending a request for a payload loopback dsx1SendResetCode sending a loopback termination request dsx1SendQRS sending a Quasi-Random Signal (QRS) test pattern dsx1Send511Pattern sending a 511 bit fixed test pattern dsx1Send3in24Pattern sending a fixed test pattern of 3 bits set in 24 dsx1SendOtherTestPattern sending a test pattern other than those described by this object")


class _Dsx1CircuitIdentifier_Type(DisplayString):
    """Custom type dsx1CircuitIdentifier based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_Dsx1CircuitIdentifier_Type.__name__ = "DisplayString"
_Dsx1CircuitIdentifier_Object = MibTableColumn
dsx1CircuitIdentifier = _Dsx1CircuitIdentifier_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 8),
    _Dsx1CircuitIdentifier_Type()
)
dsx1CircuitIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1CircuitIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CircuitIdentifier.setDescription("This variable contains the transmission vendor's circuit identifier, for the purpose of facilitating troubleshooting.")


class _Dsx1LoopbackConfig_Type(Integer32):
    """Custom type dsx1LoopbackConfig based on Integer32"""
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
        *(("dsx1NoLoop", 1),
          ("dsx1PayloadLoop", 2),
          ("dsx1LineLoop", 3),
          ("dsx1OtherLoop", 4),
          ("dsx1InwardLoop", 5),
          ("dsx1DualLoop", 6))
    )


_Dsx1LoopbackConfig_Type.__name__ = "Integer32"
_Dsx1LoopbackConfig_Object = MibTableColumn
dsx1LoopbackConfig = _Dsx1LoopbackConfig_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 9),
    _Dsx1LoopbackConfig_Type()
)
dsx1LoopbackConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1LoopbackConfig.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LoopbackConfig.setDescription("This variable represents the desired loopback configuration of the DS1 interface. Agents supporting read/write access should return inconsistentValue in response to a requested loopback state that the interface does not support. The values mean: dsx1NoLoop Not in the loopback state. A device that is not capable of performing a loopback on the interface shall always return this as its value. dsx1PayloadLoop The received signal at this interface is looped through the device. Typically the received signal is looped back for retransmission after it has passed through the device's framing function. dsx1LineLoop The received signal at this interface does not go through the device (minimum penetration) but is looped back out. dsx1OtherLoop Loopbacks that are not defined here. dsx1InwardLoop The transmitted signal at this interface is looped back and received by the same interface. What is transmitted onto the line is product dependent. dsx1DualLoop Both dsx1LineLoop and dsx1InwardLoop will be active simultaneously.")


class _Dsx1LineStatus_Type(Integer32):
    """Custom type dsx1LineStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 131071),
    )


_Dsx1LineStatus_Type.__name__ = "Integer32"
_Dsx1LineStatus_Object = MibTableColumn
dsx1LineStatus = _Dsx1LineStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 10),
    _Dsx1LineStatus_Type()
)
dsx1LineStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1LineStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LineStatus.setDescription("This variable indicates the Line Status of the interface. It contains loopback, failure, received 'alarm' and transmitted 'alarms information. The dsx1LineStatus is a bit map represented as a sum, therefore, it can represent multiple failures (alarms) and a LoopbackState simultaneously. dsx1NoAlarm must be set if and only if no other flag is set. If the dsx1loopbackState bit is set, the loopback in effect can be determined from the dsx1loopbackConfig object. The various bit positions are: 1 dsx1NoAlarm No alarm present 2 dsx1RcvFarEndLOF Far end LOF (a.k.a., Yellow Alarm) 4 dsx1XmtFarEndLOF Near end sending LOF Indication 8 dsx1RcvAIS Far end sending AIS 16 dsx1XmtAIS Near end sending AIS 32 dsx1LossOfFrame Near end LOF (a.k.a., Red Alarm) 64 dsx1LossOfSignal Near end Loss Of Signal 128 dsx1LoopbackState Near end is looped 256 dsx1T16AIS E1 TS16 AIS 512 dsx1RcvFarEndLOMF Far End Sending TS16 LOMF 1024 dsx1XmtFarEndLOMF Near End Sending TS16 LOMF 2048 dsx1RcvTestCode Near End detects a test code 4096 dsx1OtherFailure any line status not defined here 8192 dsx1UnavailSigState Near End in Unavailable Signal State 16384 dsx1NetEquipOOS Carrier Equipment Out of Service 32768 dsx1RcvPayloadAIS DS2 Payload AIS 65536 dsx1Ds2PerfThreshold DS2 Performance Threshold Exceeded")


class _Dsx1SignalMode_Type(Integer32):
    """Custom type dsx1SignalMode based on Integer32"""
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
        *(("none", 1),
          ("robbedBit", 2),
          ("bitOriented", 3),
          ("messageOriented", 4),
          ("other", 5))
    )


_Dsx1SignalMode_Type.__name__ = "Integer32"
_Dsx1SignalMode_Object = MibTableColumn
dsx1SignalMode = _Dsx1SignalMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 11),
    _Dsx1SignalMode_Type()
)
dsx1SignalMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1SignalMode.setStatus("current")
if mibBuilder.loadTexts:
    dsx1SignalMode.setDescription("'none' indicates that no bits are reserved for signaling on this channel. 'robbedBit' indicates that DS1 Robbed Bit Sig- naling is in use. 'bitOriented' indicates that E1 Channel Asso- ciated Signaling is in use. 'messageOriented' indicates that Common Chan- nel Signaling is in use either on channel 16 of an E1 link or channel 24 of a DS1.")


class _Dsx1TransmitClockSource_Type(Integer32):
    """Custom type dsx1TransmitClockSource based on Integer32"""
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


_Dsx1TransmitClockSource_Type.__name__ = "Integer32"
_Dsx1TransmitClockSource_Object = MibTableColumn
dsx1TransmitClockSource = _Dsx1TransmitClockSource_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 12),
    _Dsx1TransmitClockSource_Type()
)
dsx1TransmitClockSource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1TransmitClockSource.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TransmitClockSource.setDescription("The source of Transmit Clock. 'loopTiming' indicates that the recovered re- ceive clock is used as the transmit clock. 'localTiming' indicates that a local clock source is used or when an external clock is attached to the box containing the interface. 'throughTiming' indicates that recovered re- ceive clock from another interface is used as the transmit clock.")


class _Dsx1Fdl_Type(Integer32):
    """Custom type dsx1Fdl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_Dsx1Fdl_Type.__name__ = "Integer32"
_Dsx1Fdl_Object = MibTableColumn
dsx1Fdl = _Dsx1Fdl_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 13),
    _Dsx1Fdl_Type()
)
dsx1Fdl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1Fdl.setStatus("current")
if mibBuilder.loadTexts:
    dsx1Fdl.setDescription("This bitmap describes the use of the facili- ties data link, and is the sum of the capabili- ties. Set any bits that are appropriate: other(1), dsx1AnsiT1403(2), dsx1Att54016(4), dsx1FdlNone(8) 'other' indicates that a protocol other than one following is used. 'dsx1AnsiT1403' refers to the FDL exchange recommended by ANSI. 'dsx1Att54016' refers to ESF FDL exchanges. 'dsx1FdlNone' indicates that the device does not use the FDL.")


class _Dsx1InvalidIntervals_Type(Integer32):
    """Custom type dsx1InvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Dsx1InvalidIntervals_Type.__name__ = "Integer32"
_Dsx1InvalidIntervals_Object = MibTableColumn
dsx1InvalidIntervals = _Dsx1InvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 14),
    _Dsx1InvalidIntervals_Type()
)
dsx1InvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1InvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    dsx1InvalidIntervals.setDescription("The number of intervals in the range from 0 to dsx1ValidIntervals for which no data is available. This object will typically be zero except in cases where the data for some intervals are not available (e.g., in proxy situations).")


class _Dsx1LineLength_Type(Integer32):
    """Custom type dsx1LineLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64000),
    )


_Dsx1LineLength_Type.__name__ = "Integer32"
_Dsx1LineLength_Object = MibTableColumn
dsx1LineLength = _Dsx1LineLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 15),
    _Dsx1LineLength_Type()
)
dsx1LineLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1LineLength.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LineLength.setUnits("meters")
if mibBuilder.loadTexts:
    dsx1LineLength.setDescription("The length of the ds1 line in meters. This objects provides information for line build out circuitry. This object is only useful if the interface has configurable line build out circuitry.")
_Dsx1LineStatusLastChange_Type = TimeStamp
_Dsx1LineStatusLastChange_Object = MibTableColumn
dsx1LineStatusLastChange = _Dsx1LineStatusLastChange_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 16),
    _Dsx1LineStatusLastChange_Type()
)
dsx1LineStatusLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1LineStatusLastChange.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LineStatusLastChange.setDescription("The value of MIB II's sysUpTime object at the time this DS1 entered its current line status state. If the current state was entered prior to the last re-initialization of the proxy-agent, then this object contains a zero value.")


class _Dsx1LineStatusChangeTrapEnable_Type(Integer32):
    """Custom type dsx1LineStatusChangeTrapEnable based on Integer32"""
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


_Dsx1LineStatusChangeTrapEnable_Type.__name__ = "Integer32"
_Dsx1LineStatusChangeTrapEnable_Object = MibTableColumn
dsx1LineStatusChangeTrapEnable = _Dsx1LineStatusChangeTrapEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 17),
    _Dsx1LineStatusChangeTrapEnable_Type()
)
dsx1LineStatusChangeTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1LineStatusChangeTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LineStatusChangeTrapEnable.setDescription("Indicates whether dsx1LineStatusChange traps should be generated for this interface.")


class _Dsx1LoopbackStatus_Type(Integer32):
    """Custom type dsx1LoopbackStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 127),
    )


_Dsx1LoopbackStatus_Type.__name__ = "Integer32"
_Dsx1LoopbackStatus_Object = MibTableColumn
dsx1LoopbackStatus = _Dsx1LoopbackStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 18),
    _Dsx1LoopbackStatus_Type()
)
dsx1LoopbackStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1LoopbackStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LoopbackStatus.setDescription("This variable represents the current state of the loopback on the DS1 interface. It contains information about loopbacks established by a manager and remotely from the far end. The dsx1LoopbackStatus is a bit map represented as a sum, therefore is can represent multiple loopbacks simultaneously. The various bit positions are: 1 dsx1NoLoopback 2 dsx1NearEndPayloadLoopback 4 dsx1NearEndLineLoopback 8 dsx1NearEndOtherLoopback 16 dsx1NearEndInwardLoopback 32 dsx1FarEndPayloadLoopback 64 dsx1FarEndLineLoopback")


class _Dsx1Ds1ChannelNumber_Type(Integer32):
    """Custom type dsx1Ds1ChannelNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 28),
    )


_Dsx1Ds1ChannelNumber_Type.__name__ = "Integer32"
_Dsx1Ds1ChannelNumber_Object = MibTableColumn
dsx1Ds1ChannelNumber = _Dsx1Ds1ChannelNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 19),
    _Dsx1Ds1ChannelNumber_Type()
)
dsx1Ds1ChannelNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1Ds1ChannelNumber.setStatus("current")
if mibBuilder.loadTexts:
    dsx1Ds1ChannelNumber.setDescription("This variable represents the channel number of the DS1/E1 on its parent Ds2/E2 or DS3/E3. A value of 0 indicated this DS1/E1 does not have a parent DS3/E3.")


class _Dsx1Channelization_Type(Integer32):
    """Custom type dsx1Channelization based on Integer32"""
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
          ("enabledDs0", 2),
          ("enabledDs1", 3))
    )


_Dsx1Channelization_Type.__name__ = "Integer32"
_Dsx1Channelization_Object = MibTableColumn
dsx1Channelization = _Dsx1Channelization_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 6, 1, 20),
    _Dsx1Channelization_Type()
)
dsx1Channelization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1Channelization.setStatus("current")
if mibBuilder.loadTexts:
    dsx1Channelization.setDescription("Indicates whether this ds1/e1 is channelized or unchannelized. The value of enabledDs0 indicates that this is a DS1 channelized into DS0s. The value of enabledDs1 indicated that this is a DS2 channelized into DS1s. Setting this value will cause the creation or deletion of entries in the ifTable for the DS0s that are within the DS1.")
_Dsx1CurrentTable_Object = MibTable
dsx1CurrentTable = _Dsx1CurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7)
)
if mibBuilder.loadTexts:
    dsx1CurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentTable.setDescription("The DS1 current table contains various statistics being collected for the current 15 minute interval.")
_Dsx1CurrentEntry_Object = MibTableRow
dsx1CurrentEntry = _Dsx1CurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1)
)
dsx1CurrentEntry.setIndexNames(
    (0, "DS1-MIB", "dsx1CurrentIndex"),
)
if mibBuilder.loadTexts:
    dsx1CurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentEntry.setDescription("An entry in the DS1 Current table.")
_Dsx1CurrentIndex_Type = InterfaceIndex
_Dsx1CurrentIndex_Object = MibTableColumn
dsx1CurrentIndex = _Dsx1CurrentIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 1),
    _Dsx1CurrentIndex_Type()
)
dsx1CurrentIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentIndex.setDescription("The index value which uniquely identifies the DS1 interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value as a dsx1LineIndex object instance.")
_Dsx1CurrentESs_Type = PerfCurrentCount
_Dsx1CurrentESs_Object = MibTableColumn
dsx1CurrentESs = _Dsx1CurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 2),
    _Dsx1CurrentESs_Type()
)
dsx1CurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentESs.setDescription("The number of Errored Seconds.")
_Dsx1CurrentSESs_Type = PerfCurrentCount
_Dsx1CurrentSESs_Object = MibTableColumn
dsx1CurrentSESs = _Dsx1CurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 3),
    _Dsx1CurrentSESs_Type()
)
dsx1CurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentSESs.setDescription("The number of Severely Errored Seconds.")
_Dsx1CurrentSEFSs_Type = PerfCurrentCount
_Dsx1CurrentSEFSs_Object = MibTableColumn
dsx1CurrentSEFSs = _Dsx1CurrentSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 4),
    _Dsx1CurrentSEFSs_Type()
)
dsx1CurrentSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentSEFSs.setDescription("The number of Severely Errored Framing Seconds.")
_Dsx1CurrentUASs_Type = PerfCurrentCount
_Dsx1CurrentUASs_Object = MibTableColumn
dsx1CurrentUASs = _Dsx1CurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 5),
    _Dsx1CurrentUASs_Type()
)
dsx1CurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentUASs.setDescription("The number of Unavailable Seconds.")
_Dsx1CurrentCSSs_Type = PerfCurrentCount
_Dsx1CurrentCSSs_Object = MibTableColumn
dsx1CurrentCSSs = _Dsx1CurrentCSSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 6),
    _Dsx1CurrentCSSs_Type()
)
dsx1CurrentCSSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentCSSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentCSSs.setDescription("The number of Controlled Slip Seconds.")
_Dsx1CurrentPCVs_Type = PerfCurrentCount
_Dsx1CurrentPCVs_Object = MibTableColumn
dsx1CurrentPCVs = _Dsx1CurrentPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 7),
    _Dsx1CurrentPCVs_Type()
)
dsx1CurrentPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentPCVs.setDescription("The number of Path Coding Violations.")
_Dsx1CurrentLESs_Type = PerfCurrentCount
_Dsx1CurrentLESs_Object = MibTableColumn
dsx1CurrentLESs = _Dsx1CurrentLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 8),
    _Dsx1CurrentLESs_Type()
)
dsx1CurrentLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentLESs.setDescription("The number of Line Errored Seconds.")
_Dsx1CurrentBESs_Type = PerfCurrentCount
_Dsx1CurrentBESs_Object = MibTableColumn
dsx1CurrentBESs = _Dsx1CurrentBESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 9),
    _Dsx1CurrentBESs_Type()
)
dsx1CurrentBESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentBESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentBESs.setDescription("The number of Bursty Errored Seconds.")
_Dsx1CurrentDMs_Type = PerfCurrentCount
_Dsx1CurrentDMs_Object = MibTableColumn
dsx1CurrentDMs = _Dsx1CurrentDMs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 10),
    _Dsx1CurrentDMs_Type()
)
dsx1CurrentDMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentDMs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentDMs.setDescription("The number of Degraded Minutes.")
_Dsx1CurrentLCVs_Type = PerfCurrentCount
_Dsx1CurrentLCVs_Object = MibTableColumn
dsx1CurrentLCVs = _Dsx1CurrentLCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 7, 1, 11),
    _Dsx1CurrentLCVs_Type()
)
dsx1CurrentLCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1CurrentLCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1CurrentLCVs.setDescription("The number of Line Code Violations (LCVs).")
_Dsx1IntervalTable_Object = MibTable
dsx1IntervalTable = _Dsx1IntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8)
)
if mibBuilder.loadTexts:
    dsx1IntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalTable.setDescription("The DS1 Interval Table contains various statistics collected by each DS1 Interface over the previous 24 hours of operation. The past 24 hours are broken into 96 completed 15 minute intervals. Each row in this table represents one such interval (identified by dsx1IntervalNumber) for one specific instance (identified by dsx1IntervalIndex).")
_Dsx1IntervalEntry_Object = MibTableRow
dsx1IntervalEntry = _Dsx1IntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1)
)
dsx1IntervalEntry.setIndexNames(
    (0, "DS1-MIB", "dsx1IntervalIndex"),
    (0, "DS1-MIB", "dsx1IntervalNumber"),
)
if mibBuilder.loadTexts:
    dsx1IntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalEntry.setDescription("An entry in the DS1 Interval table.")
_Dsx1IntervalIndex_Type = InterfaceIndex
_Dsx1IntervalIndex_Object = MibTableColumn
dsx1IntervalIndex = _Dsx1IntervalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 1),
    _Dsx1IntervalIndex_Type()
)
dsx1IntervalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalIndex.setDescription("The index value which uniquely identifies the DS1 interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value as a dsx1LineIndex object instance.")


class _Dsx1IntervalNumber_Type(Integer32):
    """Custom type dsx1IntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_Dsx1IntervalNumber_Type.__name__ = "Integer32"
_Dsx1IntervalNumber_Object = MibTableColumn
dsx1IntervalNumber = _Dsx1IntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 2),
    _Dsx1IntervalNumber_Type()
)
dsx1IntervalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalNumber.setDescription("A number between 1 and 96, where 1 is the most recently completed 15 minute interval and 96 is the 15 minutes interval completed 23 hours and 45 minutes prior to interval 1.")
_Dsx1IntervalESs_Type = PerfIntervalCount
_Dsx1IntervalESs_Object = MibTableColumn
dsx1IntervalESs = _Dsx1IntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 3),
    _Dsx1IntervalESs_Type()
)
dsx1IntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalESs.setDescription("The number of Errored Seconds.")
_Dsx1IntervalSESs_Type = PerfIntervalCount
_Dsx1IntervalSESs_Object = MibTableColumn
dsx1IntervalSESs = _Dsx1IntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 4),
    _Dsx1IntervalSESs_Type()
)
dsx1IntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalSESs.setDescription("The number of Severely Errored Seconds.")
_Dsx1IntervalSEFSs_Type = PerfIntervalCount
_Dsx1IntervalSEFSs_Object = MibTableColumn
dsx1IntervalSEFSs = _Dsx1IntervalSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 5),
    _Dsx1IntervalSEFSs_Type()
)
dsx1IntervalSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalSEFSs.setDescription("The number of Severely Errored Framing Seconds.")
_Dsx1IntervalUASs_Type = PerfIntervalCount
_Dsx1IntervalUASs_Object = MibTableColumn
dsx1IntervalUASs = _Dsx1IntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 6),
    _Dsx1IntervalUASs_Type()
)
dsx1IntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalUASs.setDescription("The number of Unavailable Seconds. This object may decrease if the occurance of unavailable seconds occurs across an inteval boundary.")
_Dsx1IntervalCSSs_Type = PerfIntervalCount
_Dsx1IntervalCSSs_Object = MibTableColumn
dsx1IntervalCSSs = _Dsx1IntervalCSSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 7),
    _Dsx1IntervalCSSs_Type()
)
dsx1IntervalCSSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalCSSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalCSSs.setDescription("The number of Controlled Slip Seconds.")
_Dsx1IntervalPCVs_Type = PerfIntervalCount
_Dsx1IntervalPCVs_Object = MibTableColumn
dsx1IntervalPCVs = _Dsx1IntervalPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 8),
    _Dsx1IntervalPCVs_Type()
)
dsx1IntervalPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalPCVs.setDescription("The number of Path Coding Violations.")
_Dsx1IntervalLESs_Type = PerfIntervalCount
_Dsx1IntervalLESs_Object = MibTableColumn
dsx1IntervalLESs = _Dsx1IntervalLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 9),
    _Dsx1IntervalLESs_Type()
)
dsx1IntervalLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalLESs.setDescription("The number of Line Errored Seconds.")
_Dsx1IntervalBESs_Type = PerfIntervalCount
_Dsx1IntervalBESs_Object = MibTableColumn
dsx1IntervalBESs = _Dsx1IntervalBESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 10),
    _Dsx1IntervalBESs_Type()
)
dsx1IntervalBESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalBESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalBESs.setDescription("The number of Bursty Errored Seconds.")
_Dsx1IntervalDMs_Type = PerfIntervalCount
_Dsx1IntervalDMs_Object = MibTableColumn
dsx1IntervalDMs = _Dsx1IntervalDMs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 11),
    _Dsx1IntervalDMs_Type()
)
dsx1IntervalDMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalDMs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalDMs.setDescription("The number of Degraded Minutes.")
_Dsx1IntervalLCVs_Type = PerfIntervalCount
_Dsx1IntervalLCVs_Object = MibTableColumn
dsx1IntervalLCVs = _Dsx1IntervalLCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 12),
    _Dsx1IntervalLCVs_Type()
)
dsx1IntervalLCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalLCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalLCVs.setDescription("The number of Line Code Violations.")
_Dsx1IntervalValidData_Type = TruthValue
_Dsx1IntervalValidData_Object = MibTableColumn
dsx1IntervalValidData = _Dsx1IntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 8, 1, 13),
    _Dsx1IntervalValidData_Type()
)
dsx1IntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1IntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    dsx1IntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_Dsx1TotalTable_Object = MibTable
dsx1TotalTable = _Dsx1TotalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9)
)
if mibBuilder.loadTexts:
    dsx1TotalTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalTable.setDescription("The DS1 Total Table contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval.")
_Dsx1TotalEntry_Object = MibTableRow
dsx1TotalEntry = _Dsx1TotalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1)
)
dsx1TotalEntry.setIndexNames(
    (0, "DS1-MIB", "dsx1TotalIndex"),
)
if mibBuilder.loadTexts:
    dsx1TotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalEntry.setDescription("An entry in the DS1 Total table.")
_Dsx1TotalIndex_Type = InterfaceIndex
_Dsx1TotalIndex_Object = MibTableColumn
dsx1TotalIndex = _Dsx1TotalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 1),
    _Dsx1TotalIndex_Type()
)
dsx1TotalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalIndex.setDescription("The index value which uniquely identifies the DS1 interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value as a dsx1LineIndex object instance.")
_Dsx1TotalESs_Type = PerfTotalCount
_Dsx1TotalESs_Object = MibTableColumn
dsx1TotalESs = _Dsx1TotalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 2),
    _Dsx1TotalESs_Type()
)
dsx1TotalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalESs.setDescription("The sum of Errored Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalSESs_Type = PerfTotalCount
_Dsx1TotalSESs_Object = MibTableColumn
dsx1TotalSESs = _Dsx1TotalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 3),
    _Dsx1TotalSESs_Type()
)
dsx1TotalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalSESs.setDescription("The number of Severely Errored Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalSEFSs_Type = PerfTotalCount
_Dsx1TotalSEFSs_Object = MibTableColumn
dsx1TotalSEFSs = _Dsx1TotalSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 4),
    _Dsx1TotalSEFSs_Type()
)
dsx1TotalSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalSEFSs.setDescription("The number of Severely Errored Framing Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalUASs_Type = PerfTotalCount
_Dsx1TotalUASs_Object = MibTableColumn
dsx1TotalUASs = _Dsx1TotalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 5),
    _Dsx1TotalUASs_Type()
)
dsx1TotalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalUASs.setDescription("The number of Unavailable Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalCSSs_Type = PerfTotalCount
_Dsx1TotalCSSs_Object = MibTableColumn
dsx1TotalCSSs = _Dsx1TotalCSSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 6),
    _Dsx1TotalCSSs_Type()
)
dsx1TotalCSSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalCSSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalCSSs.setDescription("The number of Controlled Slip Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalPCVs_Type = PerfTotalCount
_Dsx1TotalPCVs_Object = MibTableColumn
dsx1TotalPCVs = _Dsx1TotalPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 7),
    _Dsx1TotalPCVs_Type()
)
dsx1TotalPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalPCVs.setDescription("The number of Path Coding Violations encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalLESs_Type = PerfTotalCount
_Dsx1TotalLESs_Object = MibTableColumn
dsx1TotalLESs = _Dsx1TotalLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 8),
    _Dsx1TotalLESs_Type()
)
dsx1TotalLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalLESs.setDescription("The number of Line Errored Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalBESs_Type = PerfTotalCount
_Dsx1TotalBESs_Object = MibTableColumn
dsx1TotalBESs = _Dsx1TotalBESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 9),
    _Dsx1TotalBESs_Type()
)
dsx1TotalBESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalBESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalBESs.setDescription("The number of Bursty Errored Seconds (BESs) encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalDMs_Type = PerfTotalCount
_Dsx1TotalDMs_Object = MibTableColumn
dsx1TotalDMs = _Dsx1TotalDMs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 10),
    _Dsx1TotalDMs_Type()
)
dsx1TotalDMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalDMs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalDMs.setDescription("The number of Degraded Minutes (DMs) encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1TotalLCVs_Type = PerfTotalCount
_Dsx1TotalLCVs_Object = MibTableColumn
dsx1TotalLCVs = _Dsx1TotalLCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 9, 1, 11),
    _Dsx1TotalLCVs_Type()
)
dsx1TotalLCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1TotalLCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1TotalLCVs.setDescription("The number of Line Code Violations (LCVs) encountered by a DS1 interface in the current 15 minute interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndCurrentTable_Object = MibTable
dsx1FarEndCurrentTable = _Dsx1FarEndCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10)
)
if mibBuilder.loadTexts:
    dsx1FarEndCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentTable.setDescription("The DS1 Far End Current table contains various statistics being collected for the current 15 minute interval. The statistics are collected from the far end messages on the Facilities Data Link. The definitions are the same as described for the near-end information.")
_Dsx1FarEndCurrentEntry_Object = MibTableRow
dsx1FarEndCurrentEntry = _Dsx1FarEndCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1)
)
dsx1FarEndCurrentEntry.setIndexNames(
    (0, "DS1-MIB", "dsx1FarEndCurrentIndex"),
)
if mibBuilder.loadTexts:
    dsx1FarEndCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentEntry.setDescription("An entry in the DS1 Far End Current table.")
_Dsx1FarEndCurrentIndex_Type = InterfaceIndex
_Dsx1FarEndCurrentIndex_Object = MibTableColumn
dsx1FarEndCurrentIndex = _Dsx1FarEndCurrentIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 1),
    _Dsx1FarEndCurrentIndex_Type()
)
dsx1FarEndCurrentIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentIndex.setDescription("The index value which uniquely identifies the DS1 interface to which this entry is applicable. The interface identified by a particular value of this index is identical to the interface identified by the same value of dsx1LineIndex.")


class _Dsx1FarEndTimeElapsed_Type(Integer32):
    """Custom type dsx1FarEndTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_Dsx1FarEndTimeElapsed_Type.__name__ = "Integer32"
_Dsx1FarEndTimeElapsed_Object = MibTableColumn
dsx1FarEndTimeElapsed = _Dsx1FarEndTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 2),
    _Dsx1FarEndTimeElapsed_Type()
)
dsx1FarEndTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the far end current error-measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _Dsx1FarEndValidIntervals_Type(Integer32):
    """Custom type dsx1FarEndValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Dsx1FarEndValidIntervals_Type.__name__ = "Integer32"
_Dsx1FarEndValidIntervals_Object = MibTableColumn
dsx1FarEndValidIntervals = _Dsx1FarEndValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 3),
    _Dsx1FarEndValidIntervals_Type()
)
dsx1FarEndValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndValidIntervals.setDescription("The number of previous far end intervals for which data was collected. The value will be 96 unless the interface was brought online within the last 24 hours, in which case the value will be the number of complete 15 minute far end intervals since the interface has been online.")
_Dsx1FarEndCurrentESs_Type = PerfCurrentCount
_Dsx1FarEndCurrentESs_Object = MibTableColumn
dsx1FarEndCurrentESs = _Dsx1FarEndCurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 4),
    _Dsx1FarEndCurrentESs_Type()
)
dsx1FarEndCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentESs.setDescription("The number of Far End Errored Seconds.")
_Dsx1FarEndCurrentSESs_Type = PerfCurrentCount
_Dsx1FarEndCurrentSESs_Object = MibTableColumn
dsx1FarEndCurrentSESs = _Dsx1FarEndCurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 5),
    _Dsx1FarEndCurrentSESs_Type()
)
dsx1FarEndCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentSESs.setDescription("The number of Far End Severely Errored Seconds.")
_Dsx1FarEndCurrentSEFSs_Type = PerfCurrentCount
_Dsx1FarEndCurrentSEFSs_Object = MibTableColumn
dsx1FarEndCurrentSEFSs = _Dsx1FarEndCurrentSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 6),
    _Dsx1FarEndCurrentSEFSs_Type()
)
dsx1FarEndCurrentSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentSEFSs.setDescription("The number of Far End Severely Errored Framing Seconds.")
_Dsx1FarEndCurrentUASs_Type = PerfCurrentCount
_Dsx1FarEndCurrentUASs_Object = MibTableColumn
dsx1FarEndCurrentUASs = _Dsx1FarEndCurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 7),
    _Dsx1FarEndCurrentUASs_Type()
)
dsx1FarEndCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentUASs.setDescription("The number of Unavailable Seconds.")
_Dsx1FarEndCurrentCSSs_Type = PerfCurrentCount
_Dsx1FarEndCurrentCSSs_Object = MibTableColumn
dsx1FarEndCurrentCSSs = _Dsx1FarEndCurrentCSSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 8),
    _Dsx1FarEndCurrentCSSs_Type()
)
dsx1FarEndCurrentCSSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentCSSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentCSSs.setDescription("The number of Far End Controlled Slip Seconds.")
_Dsx1FarEndCurrentLESs_Type = PerfCurrentCount
_Dsx1FarEndCurrentLESs_Object = MibTableColumn
dsx1FarEndCurrentLESs = _Dsx1FarEndCurrentLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 9),
    _Dsx1FarEndCurrentLESs_Type()
)
dsx1FarEndCurrentLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentLESs.setDescription("The number of Far End Line Errored Seconds.")
_Dsx1FarEndCurrentPCVs_Type = PerfCurrentCount
_Dsx1FarEndCurrentPCVs_Object = MibTableColumn
dsx1FarEndCurrentPCVs = _Dsx1FarEndCurrentPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 10),
    _Dsx1FarEndCurrentPCVs_Type()
)
dsx1FarEndCurrentPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentPCVs.setDescription("The number of Far End Path Coding Violations.")
_Dsx1FarEndCurrentBESs_Type = PerfCurrentCount
_Dsx1FarEndCurrentBESs_Object = MibTableColumn
dsx1FarEndCurrentBESs = _Dsx1FarEndCurrentBESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 11),
    _Dsx1FarEndCurrentBESs_Type()
)
dsx1FarEndCurrentBESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentBESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentBESs.setDescription("The number of Far End Bursty Errored Seconds.")
_Dsx1FarEndCurrentDMs_Type = PerfCurrentCount
_Dsx1FarEndCurrentDMs_Object = MibTableColumn
dsx1FarEndCurrentDMs = _Dsx1FarEndCurrentDMs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 12),
    _Dsx1FarEndCurrentDMs_Type()
)
dsx1FarEndCurrentDMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentDMs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndCurrentDMs.setDescription("The number of Far End Degraded Minutes.")


class _Dsx1FarEndInvalidIntervals_Type(Integer32):
    """Custom type dsx1FarEndInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_Dsx1FarEndInvalidIntervals_Type.__name__ = "Integer32"
_Dsx1FarEndInvalidIntervals_Object = MibTableColumn
dsx1FarEndInvalidIntervals = _Dsx1FarEndInvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 10, 1, 13),
    _Dsx1FarEndInvalidIntervals_Type()
)
dsx1FarEndInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndInvalidIntervals.setDescription("The number of intervals in the range from 0 to dsx1FarEndValidIntervals for which no data is available. This object will typically be zero except in cases where the data for some intervals are not available (e.g., in proxy situations).")
_Dsx1FarEndIntervalTable_Object = MibTable
dsx1FarEndIntervalTable = _Dsx1FarEndIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11)
)
if mibBuilder.loadTexts:
    dsx1FarEndIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalTable.setDescription("The DS1 Far End Interval Table contains various statistics collected by each DS1 interface over the previous 24 hours of operation. The past 24 hours are broken into 96 completed 15 minute intervals. Each row in this table represents one such interval (identified by dsx1FarEndIntervalNumber) for one specific instance (identified by dsx1FarEndIntervalIndex).")
_Dsx1FarEndIntervalEntry_Object = MibTableRow
dsx1FarEndIntervalEntry = _Dsx1FarEndIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1)
)
dsx1FarEndIntervalEntry.setIndexNames(
    (0, "DS1-MIB", "dsx1FarEndIntervalIndex"),
    (0, "DS1-MIB", "dsx1FarEndIntervalNumber"),
)
if mibBuilder.loadTexts:
    dsx1FarEndIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalEntry.setDescription("An entry in the DS1 Far End Interval table.")
_Dsx1FarEndIntervalIndex_Type = InterfaceIndex
_Dsx1FarEndIntervalIndex_Object = MibTableColumn
dsx1FarEndIntervalIndex = _Dsx1FarEndIntervalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 1),
    _Dsx1FarEndIntervalIndex_Type()
)
dsx1FarEndIntervalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalIndex.setDescription("The index value which uniquely identifies the DS1 interface to which this entry is applicable. The interface identified by a particular value of this index is identical to the interface identified by the same value of dsx1LineIndex.")


class _Dsx1FarEndIntervalNumber_Type(Integer32):
    """Custom type dsx1FarEndIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_Dsx1FarEndIntervalNumber_Type.__name__ = "Integer32"
_Dsx1FarEndIntervalNumber_Object = MibTableColumn
dsx1FarEndIntervalNumber = _Dsx1FarEndIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 2),
    _Dsx1FarEndIntervalNumber_Type()
)
dsx1FarEndIntervalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalNumber.setDescription("A number between 1 and 96, where 1 is the most recently completed 15 minute interval and 96 is the 15 minutes interval completed 23 hours and 45 minutes prior to interval 1.")
_Dsx1FarEndIntervalESs_Type = PerfIntervalCount
_Dsx1FarEndIntervalESs_Object = MibTableColumn
dsx1FarEndIntervalESs = _Dsx1FarEndIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 3),
    _Dsx1FarEndIntervalESs_Type()
)
dsx1FarEndIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalESs.setDescription("The number of Far End Errored Seconds.")
_Dsx1FarEndIntervalSESs_Type = PerfIntervalCount
_Dsx1FarEndIntervalSESs_Object = MibTableColumn
dsx1FarEndIntervalSESs = _Dsx1FarEndIntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 4),
    _Dsx1FarEndIntervalSESs_Type()
)
dsx1FarEndIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalSESs.setDescription("The number of Far End Severely Errored Seconds.")
_Dsx1FarEndIntervalSEFSs_Type = PerfIntervalCount
_Dsx1FarEndIntervalSEFSs_Object = MibTableColumn
dsx1FarEndIntervalSEFSs = _Dsx1FarEndIntervalSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 5),
    _Dsx1FarEndIntervalSEFSs_Type()
)
dsx1FarEndIntervalSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalSEFSs.setDescription("The number of Far End Severely Errored Framing Seconds.")
_Dsx1FarEndIntervalUASs_Type = PerfIntervalCount
_Dsx1FarEndIntervalUASs_Object = MibTableColumn
dsx1FarEndIntervalUASs = _Dsx1FarEndIntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 6),
    _Dsx1FarEndIntervalUASs_Type()
)
dsx1FarEndIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalUASs.setDescription("The number of Unavailable Seconds.")
_Dsx1FarEndIntervalCSSs_Type = PerfIntervalCount
_Dsx1FarEndIntervalCSSs_Object = MibTableColumn
dsx1FarEndIntervalCSSs = _Dsx1FarEndIntervalCSSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 7),
    _Dsx1FarEndIntervalCSSs_Type()
)
dsx1FarEndIntervalCSSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalCSSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalCSSs.setDescription("The number of Far End Controlled Slip Seconds.")
_Dsx1FarEndIntervalLESs_Type = PerfIntervalCount
_Dsx1FarEndIntervalLESs_Object = MibTableColumn
dsx1FarEndIntervalLESs = _Dsx1FarEndIntervalLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 8),
    _Dsx1FarEndIntervalLESs_Type()
)
dsx1FarEndIntervalLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalLESs.setDescription("The number of Far End Line Errored Seconds.")
_Dsx1FarEndIntervalPCVs_Type = PerfIntervalCount
_Dsx1FarEndIntervalPCVs_Object = MibTableColumn
dsx1FarEndIntervalPCVs = _Dsx1FarEndIntervalPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 9),
    _Dsx1FarEndIntervalPCVs_Type()
)
dsx1FarEndIntervalPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalPCVs.setDescription("The number of Far End Path Coding Violations.")
_Dsx1FarEndIntervalBESs_Type = PerfIntervalCount
_Dsx1FarEndIntervalBESs_Object = MibTableColumn
dsx1FarEndIntervalBESs = _Dsx1FarEndIntervalBESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 10),
    _Dsx1FarEndIntervalBESs_Type()
)
dsx1FarEndIntervalBESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalBESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalBESs.setDescription("The number of Far End Bursty Errored Seconds.")
_Dsx1FarEndIntervalDMs_Type = PerfIntervalCount
_Dsx1FarEndIntervalDMs_Object = MibTableColumn
dsx1FarEndIntervalDMs = _Dsx1FarEndIntervalDMs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 11),
    _Dsx1FarEndIntervalDMs_Type()
)
dsx1FarEndIntervalDMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalDMs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalDMs.setDescription("The number of Far End Degraded Minutes.")
_Dsx1FarEndIntervalValidData_Type = TruthValue
_Dsx1FarEndIntervalValidData_Object = MibTableColumn
dsx1FarEndIntervalValidData = _Dsx1FarEndIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 11, 1, 12),
    _Dsx1FarEndIntervalValidData_Type()
)
dsx1FarEndIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_Dsx1FarEndTotalTable_Object = MibTable
dsx1FarEndTotalTable = _Dsx1FarEndTotalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12)
)
if mibBuilder.loadTexts:
    dsx1FarEndTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalTable.setDescription("The DS1 Far End Total Table contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval.")
_Dsx1FarEndTotalEntry_Object = MibTableRow
dsx1FarEndTotalEntry = _Dsx1FarEndTotalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1)
)
dsx1FarEndTotalEntry.setIndexNames(
    (0, "DS1-MIB", "dsx1FarEndTotalIndex"),
)
if mibBuilder.loadTexts:
    dsx1FarEndTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalEntry.setDescription("An entry in the DS1 Far End Total table.")
_Dsx1FarEndTotalIndex_Type = InterfaceIndex
_Dsx1FarEndTotalIndex_Object = MibTableColumn
dsx1FarEndTotalIndex = _Dsx1FarEndTotalIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 1),
    _Dsx1FarEndTotalIndex_Type()
)
dsx1FarEndTotalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalIndex.setDescription("The index value which uniquely identifies the DS1 interface to which this entry is applicable. The interface identified by a particular value of this index is identical to the interface identified by the same value of dsx1LineIndex.")
_Dsx1FarEndTotalESs_Type = PerfTotalCount
_Dsx1FarEndTotalESs_Object = MibTableColumn
dsx1FarEndTotalESs = _Dsx1FarEndTotalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 2),
    _Dsx1FarEndTotalESs_Type()
)
dsx1FarEndTotalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalESs.setDescription("The number of Far End Errored Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndTotalSESs_Type = PerfTotalCount
_Dsx1FarEndTotalSESs_Object = MibTableColumn
dsx1FarEndTotalSESs = _Dsx1FarEndTotalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 3),
    _Dsx1FarEndTotalSESs_Type()
)
dsx1FarEndTotalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalSESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalSESs.setDescription("The number of Far End Severely Errored Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndTotalSEFSs_Type = PerfTotalCount
_Dsx1FarEndTotalSEFSs_Object = MibTableColumn
dsx1FarEndTotalSEFSs = _Dsx1FarEndTotalSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 4),
    _Dsx1FarEndTotalSEFSs_Type()
)
dsx1FarEndTotalSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalSEFSs.setDescription("The number of Far End Severely Errored Framing Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndTotalUASs_Type = PerfTotalCount
_Dsx1FarEndTotalUASs_Object = MibTableColumn
dsx1FarEndTotalUASs = _Dsx1FarEndTotalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 5),
    _Dsx1FarEndTotalUASs_Type()
)
dsx1FarEndTotalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalUASs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalUASs.setDescription("The number of Unavailable Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndTotalCSSs_Type = PerfTotalCount
_Dsx1FarEndTotalCSSs_Object = MibTableColumn
dsx1FarEndTotalCSSs = _Dsx1FarEndTotalCSSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 6),
    _Dsx1FarEndTotalCSSs_Type()
)
dsx1FarEndTotalCSSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalCSSs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalCSSs.setDescription("The number of Far End Controlled Slip Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndTotalLESs_Type = PerfTotalCount
_Dsx1FarEndTotalLESs_Object = MibTableColumn
dsx1FarEndTotalLESs = _Dsx1FarEndTotalLESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 7),
    _Dsx1FarEndTotalLESs_Type()
)
dsx1FarEndTotalLESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalLESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalLESs.setDescription("The number of Far End Line Errored Seconds encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndTotalPCVs_Type = PerfTotalCount
_Dsx1FarEndTotalPCVs_Object = MibTableColumn
dsx1FarEndTotalPCVs = _Dsx1FarEndTotalPCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 8),
    _Dsx1FarEndTotalPCVs_Type()
)
dsx1FarEndTotalPCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalPCVs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalPCVs.setDescription("The number of Far End Path Coding Violations reported via the far end block error count encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndTotalBESs_Type = PerfTotalCount
_Dsx1FarEndTotalBESs_Object = MibTableColumn
dsx1FarEndTotalBESs = _Dsx1FarEndTotalBESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 9),
    _Dsx1FarEndTotalBESs_Type()
)
dsx1FarEndTotalBESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalBESs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalBESs.setDescription("The number of Bursty Errored Seconds (BESs) encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FarEndTotalDMs_Type = PerfTotalCount
_Dsx1FarEndTotalDMs_Object = MibTableColumn
dsx1FarEndTotalDMs = _Dsx1FarEndTotalDMs_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 12, 1, 10),
    _Dsx1FarEndTotalDMs_Type()
)
dsx1FarEndTotalDMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FarEndTotalDMs.setStatus("current")
if mibBuilder.loadTexts:
    dsx1FarEndTotalDMs.setDescription("The number of Degraded Minutes (DMs) encountered by a DS1 interface in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_Dsx1FracTable_Object = MibTable
dsx1FracTable = _Dsx1FracTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 13)
)
if mibBuilder.loadTexts:
    dsx1FracTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx1FracTable.setDescription("This table is deprecated in favour of using ifStackTable. The table was mandatory for systems dividing a DS1 into channels containing different data streams that are of local interest. Systems which are indifferent to data content, such as CSUs, need not implement it. The DS1 fractional table identifies which DS1 channels associated with a CSU are being used to support a logical interface, i.e., an entry in the interfaces table from the Internet-standard MIB. For example, consider an application managing a North American ISDN Primary Rate link whose division is a 384 kbit/s H1 _B_ Channel for Video, a second H1 for data to a primary routing peer, and 12 64 kbit/s H0 _B_ Channels. Consider that some subset of the H0 channels are used for voice and the remainder are available for dynamic data calls. We count a total of 14 interfaces multiplexed onto the DS1 interface. Six DS1 channels (for the sake of the example, channels 1..6) are used for Video, six more (7..11 and 13) are used for data, and the remaining 12 are are in channels 12 and 14..24. Let us further imagine that ifIndex 2 is of type DS1 and refers to the DS1 interface, and that the interfaces layered onto it are numbered 3..16. We might describe the allocation of channels, in the dsx1FracTable, as follows: dsx1FracIfIndex.2. 1 = 3 dsx1FracIfIndex.2.13 = 4 dsx1FracIfIndex.2. 2 = 3 dsx1FracIfIndex.2.14 = 6 dsx1FracIfIndex.2. 3 = 3 dsx1FracIfIndex.2.15 = 7 dsx1FracIfIndex.2. 4 = 3 dsx1FracIfIndex.2.16 = 8 dsx1FracIfIndex.2. 5 = 3 dsx1FracIfIndex.2.17 = 9 dsx1FracIfIndex.2. 6 = 3 dsx1FracIfIndex.2.18 = 10 dsx1FracIfIndex.2. 7 = 4 dsx1FracIfIndex.2.19 = 11 dsx1FracIfIndex.2. 8 = 4 dsx1FracIfIndex.2.20 = 12 dsx1FracIfIndex.2. 9 = 4 dsx1FracIfIndex.2.21 = 13 dsx1FracIfIndex.2.10 = 4 dsx1FracIfIndex.2.22 = 14 dsx1FracIfIndex.2.11 = 4 dsx1FracIfIndex.2.23 = 15 dsx1FracIfIndex.2.12 = 5 dsx1FracIfIndex.2.24 = 16 For North American (DS1) interfaces, there are 24 legal channels, numbered 1 through 24. For G.704 interfaces, there are 31 legal channels, numbered 1 through 31. The channels (1..31) correspond directly to the equivalently numbered time-slots.")
_Dsx1FracEntry_Object = MibTableRow
dsx1FracEntry = _Dsx1FracEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 13, 1)
)
dsx1FracEntry.setIndexNames(
    (0, "DS1-MIB", "dsx1FracIndex"),
    (0, "DS1-MIB", "dsx1FracNumber"),
)
if mibBuilder.loadTexts:
    dsx1FracEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx1FracEntry.setDescription("An entry in the DS1 Fractional table.")


class _Dsx1FracIndex_Type(Integer32):
    """Custom type dsx1FracIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Dsx1FracIndex_Type.__name__ = "Integer32"
_Dsx1FracIndex_Object = MibTableColumn
dsx1FracIndex = _Dsx1FracIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 13, 1, 1),
    _Dsx1FracIndex_Type()
)
dsx1FracIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FracIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx1FracIndex.setDescription("The index value which uniquely identifies the DS1 interface to which this entry is applicable The interface identified by a particular value of this index is the same interface as identified by the same value an dsx1LineIndex object instance.")


class _Dsx1FracNumber_Type(Integer32):
    """Custom type dsx1FracNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_Dsx1FracNumber_Type.__name__ = "Integer32"
_Dsx1FracNumber_Object = MibTableColumn
dsx1FracNumber = _Dsx1FracNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 13, 1, 2),
    _Dsx1FracNumber_Type()
)
dsx1FracNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1FracNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx1FracNumber.setDescription("The channel number for this entry.")


class _Dsx1FracIfIndex_Type(Integer32):
    """Custom type dsx1FracIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Dsx1FracIfIndex_Type.__name__ = "Integer32"
_Dsx1FracIfIndex_Object = MibTableColumn
dsx1FracIfIndex = _Dsx1FracIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 13, 1, 3),
    _Dsx1FracIfIndex_Type()
)
dsx1FracIfIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx1FracIfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    dsx1FracIfIndex.setDescription("An index value that uniquely identifies an interface. The interface identified by a particular value of this index is the same interface as identified by the same value an ifIndex object instance. If no interface is currently using a channel, the value should be zero. If a single interface occupies more than one time slot, that ifIndex value will be found in multiple time slots.")
_Ds1Conformance_ObjectIdentity = ObjectIdentity
ds1Conformance = _Ds1Conformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 18, 14)
)
_Ds1Groups_ObjectIdentity = ObjectIdentity
ds1Groups = _Ds1Groups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1)
)
_Ds1Compliances_ObjectIdentity = ObjectIdentity
ds1Compliances = _Ds1Compliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 2)
)
_Ds1Traps_ObjectIdentity = ObjectIdentity
ds1Traps = _Ds1Traps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 18, 15)
)
_Dsx1ChanMappingTable_Object = MibTable
dsx1ChanMappingTable = _Dsx1ChanMappingTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 16)
)
if mibBuilder.loadTexts:
    dsx1ChanMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx1ChanMappingTable.setDescription("The DS1 Channel Mapping table. This table maps a DS1 channel number on a particular DS3 into an ifIndex. In the presence of DS2s, this table can be used to map a DS2 channel number on a DS3 into an ifIndex, or used to map a DS1 channel number on a DS2 onto an ifIndex.")
_Dsx1ChanMappingEntry_Object = MibTableRow
dsx1ChanMappingEntry = _Dsx1ChanMappingEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 16, 1)
)
dsx1ChanMappingEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DS1-MIB", "dsx1Ds1ChannelNumber"),
)
if mibBuilder.loadTexts:
    dsx1ChanMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx1ChanMappingEntry.setDescription("An entry in the DS1 Channel Mapping table. There is an entry in this table corresponding to each ds1 ifEntry within any interface that is channelized to the individual ds1 ifEntry level. This table is intended to facilitate mapping from channelized interface / channel number to DS1 ifEntry. (e.g. mapping (DS3 ifIndex, DS1 Channel Number) -> ifIndex) While this table provides information that can also be found in the ifStackTable and dsx1ConfigTable, it provides this same information with a single table lookup, rather than by walking the ifStackTable to find the various constituent ds1 ifTable entries, and testing various dsx1ConfigTable entries to check for the entry with the applicable DS1 channel number.")
_Dsx1ChanMappedIfIndex_Type = InterfaceIndex
_Dsx1ChanMappedIfIndex_Object = MibTableColumn
dsx1ChanMappedIfIndex = _Dsx1ChanMappedIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 18, 16, 1, 1),
    _Dsx1ChanMappedIfIndex_Type()
)
dsx1ChanMappedIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1ChanMappedIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx1ChanMappedIfIndex.setDescription("This object indicates the ifIndex value assigned by the agent for the individual ds1 ifEntry that corresponds to the given DS1 channel number (specified by the INDEX element dsx1Ds1ChannelNumber) of the given channelized interface (specified by INDEX element ifIndex).")

# Managed Objects groups

ds1NearEndConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 1)
)
ds1NearEndConfigGroup.setObjects(
      *(("DS1-MIB", "dsx1LineIndex"),
        ("DS1-MIB", "dsx1TimeElapsed"),
        ("DS1-MIB", "dsx1ValidIntervals"),
        ("DS1-MIB", "dsx1LineType"),
        ("DS1-MIB", "dsx1LineCoding"),
        ("DS1-MIB", "dsx1SendCode"),
        ("DS1-MIB", "dsx1CircuitIdentifier"),
        ("DS1-MIB", "dsx1LoopbackConfig"),
        ("DS1-MIB", "dsx1LineStatus"),
        ("DS1-MIB", "dsx1SignalMode"),
        ("DS1-MIB", "dsx1TransmitClockSource"),
        ("DS1-MIB", "dsx1Fdl"),
        ("DS1-MIB", "dsx1InvalidIntervals"),
        ("DS1-MIB", "dsx1LineLength"),
        ("DS1-MIB", "dsx1LoopbackStatus"),
        ("DS1-MIB", "dsx1Ds1ChannelNumber"),
        ("DS1-MIB", "dsx1Channelization"))
)
if mibBuilder.loadTexts:
    ds1NearEndConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds1NearEndConfigGroup.setDescription("A collection of objects providing configuration information applicable to all DS1 interfaces.")

ds1NearEndStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 2)
)
ds1NearEndStatisticsGroup.setObjects(
      *(("DS1-MIB", "dsx1CurrentIndex"),
        ("DS1-MIB", "dsx1CurrentESs"),
        ("DS1-MIB", "dsx1CurrentSESs"),
        ("DS1-MIB", "dsx1CurrentSEFSs"),
        ("DS1-MIB", "dsx1CurrentUASs"),
        ("DS1-MIB", "dsx1CurrentCSSs"),
        ("DS1-MIB", "dsx1CurrentPCVs"),
        ("DS1-MIB", "dsx1CurrentLESs"),
        ("DS1-MIB", "dsx1CurrentBESs"),
        ("DS1-MIB", "dsx1CurrentDMs"),
        ("DS1-MIB", "dsx1CurrentLCVs"),
        ("DS1-MIB", "dsx1IntervalIndex"),
        ("DS1-MIB", "dsx1IntervalNumber"),
        ("DS1-MIB", "dsx1IntervalESs"),
        ("DS1-MIB", "dsx1IntervalSESs"),
        ("DS1-MIB", "dsx1IntervalSEFSs"),
        ("DS1-MIB", "dsx1IntervalUASs"),
        ("DS1-MIB", "dsx1IntervalCSSs"),
        ("DS1-MIB", "dsx1IntervalPCVs"),
        ("DS1-MIB", "dsx1IntervalLESs"),
        ("DS1-MIB", "dsx1IntervalBESs"),
        ("DS1-MIB", "dsx1IntervalDMs"),
        ("DS1-MIB", "dsx1IntervalLCVs"),
        ("DS1-MIB", "dsx1IntervalValidData"),
        ("DS1-MIB", "dsx1TotalIndex"),
        ("DS1-MIB", "dsx1TotalESs"),
        ("DS1-MIB", "dsx1TotalSESs"),
        ("DS1-MIB", "dsx1TotalSEFSs"),
        ("DS1-MIB", "dsx1TotalUASs"),
        ("DS1-MIB", "dsx1TotalCSSs"),
        ("DS1-MIB", "dsx1TotalPCVs"),
        ("DS1-MIB", "dsx1TotalLESs"),
        ("DS1-MIB", "dsx1TotalBESs"),
        ("DS1-MIB", "dsx1TotalDMs"),
        ("DS1-MIB", "dsx1TotalLCVs"))
)
if mibBuilder.loadTexts:
    ds1NearEndStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds1NearEndStatisticsGroup.setDescription("A collection of objects providing statistics information applicable to all DS1 interfaces.")

ds1FarEndGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 3)
)
ds1FarEndGroup.setObjects(
      *(("DS1-MIB", "dsx1FarEndCurrentIndex"),
        ("DS1-MIB", "dsx1FarEndTimeElapsed"),
        ("DS1-MIB", "dsx1FarEndValidIntervals"),
        ("DS1-MIB", "dsx1FarEndCurrentESs"),
        ("DS1-MIB", "dsx1FarEndCurrentSESs"),
        ("DS1-MIB", "dsx1FarEndCurrentSEFSs"),
        ("DS1-MIB", "dsx1FarEndCurrentUASs"),
        ("DS1-MIB", "dsx1FarEndCurrentCSSs"),
        ("DS1-MIB", "dsx1FarEndCurrentLESs"),
        ("DS1-MIB", "dsx1FarEndCurrentPCVs"),
        ("DS1-MIB", "dsx1FarEndCurrentBESs"),
        ("DS1-MIB", "dsx1FarEndCurrentDMs"),
        ("DS1-MIB", "dsx1FarEndInvalidIntervals"),
        ("DS1-MIB", "dsx1FarEndIntervalIndex"),
        ("DS1-MIB", "dsx1FarEndIntervalNumber"),
        ("DS1-MIB", "dsx1FarEndIntervalESs"),
        ("DS1-MIB", "dsx1FarEndIntervalSESs"),
        ("DS1-MIB", "dsx1FarEndIntervalSEFSs"),
        ("DS1-MIB", "dsx1FarEndIntervalUASs"),
        ("DS1-MIB", "dsx1FarEndIntervalCSSs"),
        ("DS1-MIB", "dsx1FarEndIntervalLESs"),
        ("DS1-MIB", "dsx1FarEndIntervalPCVs"),
        ("DS1-MIB", "dsx1FarEndIntervalBESs"),
        ("DS1-MIB", "dsx1FarEndIntervalDMs"),
        ("DS1-MIB", "dsx1FarEndIntervalValidData"),
        ("DS1-MIB", "dsx1FarEndTotalIndex"),
        ("DS1-MIB", "dsx1FarEndTotalESs"),
        ("DS1-MIB", "dsx1FarEndTotalSESs"),
        ("DS1-MIB", "dsx1FarEndTotalSEFSs"),
        ("DS1-MIB", "dsx1FarEndTotalUASs"),
        ("DS1-MIB", "dsx1FarEndTotalCSSs"),
        ("DS1-MIB", "dsx1FarEndTotalLESs"),
        ("DS1-MIB", "dsx1FarEndTotalPCVs"),
        ("DS1-MIB", "dsx1FarEndTotalBESs"),
        ("DS1-MIB", "dsx1FarEndTotalDMs"))
)
if mibBuilder.loadTexts:
    ds1FarEndGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds1FarEndGroup.setDescription("A collection of objects providing remote configuration and statistics information.")

ds1DeprecatedGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 4)
)
ds1DeprecatedGroup.setObjects(
      *(("DS1-MIB", "dsx1IfIndex"),
        ("DS1-MIB", "dsx1FracIndex"),
        ("DS1-MIB", "dsx1FracNumber"),
        ("DS1-MIB", "dsx1FracIfIndex"))
)
if mibBuilder.loadTexts:
    ds1DeprecatedGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ds1DeprecatedGroup.setDescription("A collection of obsolete objects that may be implemented for backwards compatibility.")

ds1NearEndOptionalConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 5)
)
ds1NearEndOptionalConfigGroup.setObjects(
      *(("DS1-MIB", "dsx1LineStatusLastChange"),
        ("DS1-MIB", "dsx1LineStatusChangeTrapEnable"))
)
if mibBuilder.loadTexts:
    ds1NearEndOptionalConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds1NearEndOptionalConfigGroup.setDescription("A collection of objects that may be implemented on DS1 and DS2 interfaces.")

ds1DS2Group = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 6)
)
ds1DS2Group.setObjects(
      *(("DS1-MIB", "dsx1LineIndex"),
        ("DS1-MIB", "dsx1LineType"),
        ("DS1-MIB", "dsx1LineCoding"),
        ("DS1-MIB", "dsx1SendCode"),
        ("DS1-MIB", "dsx1LineStatus"),
        ("DS1-MIB", "dsx1SignalMode"),
        ("DS1-MIB", "dsx1TransmitClockSource"),
        ("DS1-MIB", "dsx1Channelization"))
)
if mibBuilder.loadTexts:
    ds1DS2Group.setStatus("current")
if mibBuilder.loadTexts:
    ds1DS2Group.setDescription("A collection of objects providing information about DS2 (6,312 kbps) and E2 (8,448 kbps) systems.")

ds1TransStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 7)
)
ds1TransStatsGroup.setObjects(
      *(("DS1-MIB", "dsx1CurrentESs"),
        ("DS1-MIB", "dsx1CurrentSESs"),
        ("DS1-MIB", "dsx1CurrentUASs"),
        ("DS1-MIB", "dsx1IntervalESs"),
        ("DS1-MIB", "dsx1IntervalSESs"),
        ("DS1-MIB", "dsx1IntervalUASs"),
        ("DS1-MIB", "dsx1TotalESs"),
        ("DS1-MIB", "dsx1TotalSESs"),
        ("DS1-MIB", "dsx1TotalUASs"))
)
if mibBuilder.loadTexts:
    ds1TransStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds1TransStatsGroup.setDescription("A collection of objects which are the statistics which can be collected from a ds1 interface that is running transparent or unframed lineType. Statistics not in this list should return noSuchInstance.")

ds1ChanMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 9)
)
ds1ChanMappingGroup.setObjects(
    ("DS1-MIB", "dsx1ChanMappedIfIndex")
)
if mibBuilder.loadTexts:
    ds1ChanMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds1ChanMappingGroup.setDescription("A collection of objects that give an mapping of DS3 Channel (ds1ChannelNumber) to ifIndex.")


# Notification objects

dsx1LineStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 18, 15, 0, 1)
)
dsx1LineStatusChange.setObjects(
      *(("DS1-MIB", "dsx1LineStatus"),
        ("DS1-MIB", "dsx1LineStatusLastChange"))
)
if mibBuilder.loadTexts:
    dsx1LineStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dsx1LineStatusChange.setDescription("A dsx1LineStatusChange trap is sent when the value of an instance dsx1LineStatus changes. It can be utilized by an NMS to trigger polls. When the line status change results from a higher level line status change (i.e. ds3), then no traps for the ds1 are sent.")


# Notifications groups

ds1NearEndOptionalTrapGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 1, 8)
)
ds1NearEndOptionalTrapGroup.setObjects(
    ("DS1-MIB", "dsx1LineStatusChange")
)
if mibBuilder.loadTexts:
    ds1NearEndOptionalTrapGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ds1NearEndOptionalTrapGroup.setDescription("A collection of notifications that may be implemented on DS1 and DS2 interfaces.")


# Agent capabilities


# Module compliance

ds1Compliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 2, 1)
)
ds1Compliance.setObjects(
      *(("DS1-MIB", "ds1NearEndConfigGroup"),
        ("DS1-MIB", "ds1NearEndStatisticsGroup"),
        ("DS1-MIB", "ds1FarEndGroup"),
        ("DS1-MIB", "ds1NearEndOptionalConfigGroup"),
        ("DS1-MIB", "ds1DS2Group"),
        ("DS1-MIB", "ds1TransStatsGroup"),
        ("DS1-MIB", "ds1ChanMappingGroup"))
)
if mibBuilder.loadTexts:
    ds1Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ds1Compliance.setDescription("The compliance statement for T1 and E1 interfaces.")

ds1MibT1PriCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 2, 2)
)
ds1MibT1PriCompliance.setObjects(
      *(("DS1-MIB", "ds1NearEndConfigGroup"),
        ("DS1-MIB", "ds1NearEndStatisticsGroup"))
)
if mibBuilder.loadTexts:
    ds1MibT1PriCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ds1MibT1PriCompliance.setDescription("Compliance statement for using this MIB for ISDN Primary Rate interfaces on T1 lines.")

ds1MibE1PriCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 2, 3)
)
ds1MibE1PriCompliance.setObjects(
      *(("DS1-MIB", "ds1NearEndConfigGroup"),
        ("DS1-MIB", "ds1NearEndStatisticsGroup"))
)
if mibBuilder.loadTexts:
    ds1MibE1PriCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ds1MibE1PriCompliance.setDescription("Compliance statement for using this MIB for ISDN Primary Rate interfaces on E1 lines.")

ds1Ds2Compliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 18, 14, 2, 4)
)
ds1Ds2Compliance.setObjects(
    ("DS1-MIB", "ds1DS2Group")
)
if mibBuilder.loadTexts:
    ds1Ds2Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ds1Ds2Compliance.setDescription("Compliance statement for using this MIB for DS2 interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DS1-MIB",
    **{"ds1": ds1,
       "dsx1ConfigTable": dsx1ConfigTable,
       "dsx1ConfigEntry": dsx1ConfigEntry,
       "dsx1LineIndex": dsx1LineIndex,
       "dsx1IfIndex": dsx1IfIndex,
       "dsx1TimeElapsed": dsx1TimeElapsed,
       "dsx1ValidIntervals": dsx1ValidIntervals,
       "dsx1LineType": dsx1LineType,
       "dsx1LineCoding": dsx1LineCoding,
       "dsx1SendCode": dsx1SendCode,
       "dsx1CircuitIdentifier": dsx1CircuitIdentifier,
       "dsx1LoopbackConfig": dsx1LoopbackConfig,
       "dsx1LineStatus": dsx1LineStatus,
       "dsx1SignalMode": dsx1SignalMode,
       "dsx1TransmitClockSource": dsx1TransmitClockSource,
       "dsx1Fdl": dsx1Fdl,
       "dsx1InvalidIntervals": dsx1InvalidIntervals,
       "dsx1LineLength": dsx1LineLength,
       "dsx1LineStatusLastChange": dsx1LineStatusLastChange,
       "dsx1LineStatusChangeTrapEnable": dsx1LineStatusChangeTrapEnable,
       "dsx1LoopbackStatus": dsx1LoopbackStatus,
       "dsx1Ds1ChannelNumber": dsx1Ds1ChannelNumber,
       "dsx1Channelization": dsx1Channelization,
       "dsx1CurrentTable": dsx1CurrentTable,
       "dsx1CurrentEntry": dsx1CurrentEntry,
       "dsx1CurrentIndex": dsx1CurrentIndex,
       "dsx1CurrentESs": dsx1CurrentESs,
       "dsx1CurrentSESs": dsx1CurrentSESs,
       "dsx1CurrentSEFSs": dsx1CurrentSEFSs,
       "dsx1CurrentUASs": dsx1CurrentUASs,
       "dsx1CurrentCSSs": dsx1CurrentCSSs,
       "dsx1CurrentPCVs": dsx1CurrentPCVs,
       "dsx1CurrentLESs": dsx1CurrentLESs,
       "dsx1CurrentBESs": dsx1CurrentBESs,
       "dsx1CurrentDMs": dsx1CurrentDMs,
       "dsx1CurrentLCVs": dsx1CurrentLCVs,
       "dsx1IntervalTable": dsx1IntervalTable,
       "dsx1IntervalEntry": dsx1IntervalEntry,
       "dsx1IntervalIndex": dsx1IntervalIndex,
       "dsx1IntervalNumber": dsx1IntervalNumber,
       "dsx1IntervalESs": dsx1IntervalESs,
       "dsx1IntervalSESs": dsx1IntervalSESs,
       "dsx1IntervalSEFSs": dsx1IntervalSEFSs,
       "dsx1IntervalUASs": dsx1IntervalUASs,
       "dsx1IntervalCSSs": dsx1IntervalCSSs,
       "dsx1IntervalPCVs": dsx1IntervalPCVs,
       "dsx1IntervalLESs": dsx1IntervalLESs,
       "dsx1IntervalBESs": dsx1IntervalBESs,
       "dsx1IntervalDMs": dsx1IntervalDMs,
       "dsx1IntervalLCVs": dsx1IntervalLCVs,
       "dsx1IntervalValidData": dsx1IntervalValidData,
       "dsx1TotalTable": dsx1TotalTable,
       "dsx1TotalEntry": dsx1TotalEntry,
       "dsx1TotalIndex": dsx1TotalIndex,
       "dsx1TotalESs": dsx1TotalESs,
       "dsx1TotalSESs": dsx1TotalSESs,
       "dsx1TotalSEFSs": dsx1TotalSEFSs,
       "dsx1TotalUASs": dsx1TotalUASs,
       "dsx1TotalCSSs": dsx1TotalCSSs,
       "dsx1TotalPCVs": dsx1TotalPCVs,
       "dsx1TotalLESs": dsx1TotalLESs,
       "dsx1TotalBESs": dsx1TotalBESs,
       "dsx1TotalDMs": dsx1TotalDMs,
       "dsx1TotalLCVs": dsx1TotalLCVs,
       "dsx1FarEndCurrentTable": dsx1FarEndCurrentTable,
       "dsx1FarEndCurrentEntry": dsx1FarEndCurrentEntry,
       "dsx1FarEndCurrentIndex": dsx1FarEndCurrentIndex,
       "dsx1FarEndTimeElapsed": dsx1FarEndTimeElapsed,
       "dsx1FarEndValidIntervals": dsx1FarEndValidIntervals,
       "dsx1FarEndCurrentESs": dsx1FarEndCurrentESs,
       "dsx1FarEndCurrentSESs": dsx1FarEndCurrentSESs,
       "dsx1FarEndCurrentSEFSs": dsx1FarEndCurrentSEFSs,
       "dsx1FarEndCurrentUASs": dsx1FarEndCurrentUASs,
       "dsx1FarEndCurrentCSSs": dsx1FarEndCurrentCSSs,
       "dsx1FarEndCurrentLESs": dsx1FarEndCurrentLESs,
       "dsx1FarEndCurrentPCVs": dsx1FarEndCurrentPCVs,
       "dsx1FarEndCurrentBESs": dsx1FarEndCurrentBESs,
       "dsx1FarEndCurrentDMs": dsx1FarEndCurrentDMs,
       "dsx1FarEndInvalidIntervals": dsx1FarEndInvalidIntervals,
       "dsx1FarEndIntervalTable": dsx1FarEndIntervalTable,
       "dsx1FarEndIntervalEntry": dsx1FarEndIntervalEntry,
       "dsx1FarEndIntervalIndex": dsx1FarEndIntervalIndex,
       "dsx1FarEndIntervalNumber": dsx1FarEndIntervalNumber,
       "dsx1FarEndIntervalESs": dsx1FarEndIntervalESs,
       "dsx1FarEndIntervalSESs": dsx1FarEndIntervalSESs,
       "dsx1FarEndIntervalSEFSs": dsx1FarEndIntervalSEFSs,
       "dsx1FarEndIntervalUASs": dsx1FarEndIntervalUASs,
       "dsx1FarEndIntervalCSSs": dsx1FarEndIntervalCSSs,
       "dsx1FarEndIntervalLESs": dsx1FarEndIntervalLESs,
       "dsx1FarEndIntervalPCVs": dsx1FarEndIntervalPCVs,
       "dsx1FarEndIntervalBESs": dsx1FarEndIntervalBESs,
       "dsx1FarEndIntervalDMs": dsx1FarEndIntervalDMs,
       "dsx1FarEndIntervalValidData": dsx1FarEndIntervalValidData,
       "dsx1FarEndTotalTable": dsx1FarEndTotalTable,
       "dsx1FarEndTotalEntry": dsx1FarEndTotalEntry,
       "dsx1FarEndTotalIndex": dsx1FarEndTotalIndex,
       "dsx1FarEndTotalESs": dsx1FarEndTotalESs,
       "dsx1FarEndTotalSESs": dsx1FarEndTotalSESs,
       "dsx1FarEndTotalSEFSs": dsx1FarEndTotalSEFSs,
       "dsx1FarEndTotalUASs": dsx1FarEndTotalUASs,
       "dsx1FarEndTotalCSSs": dsx1FarEndTotalCSSs,
       "dsx1FarEndTotalLESs": dsx1FarEndTotalLESs,
       "dsx1FarEndTotalPCVs": dsx1FarEndTotalPCVs,
       "dsx1FarEndTotalBESs": dsx1FarEndTotalBESs,
       "dsx1FarEndTotalDMs": dsx1FarEndTotalDMs,
       "dsx1FracTable": dsx1FracTable,
       "dsx1FracEntry": dsx1FracEntry,
       "dsx1FracIndex": dsx1FracIndex,
       "dsx1FracNumber": dsx1FracNumber,
       "dsx1FracIfIndex": dsx1FracIfIndex,
       "ds1Conformance": ds1Conformance,
       "ds1Groups": ds1Groups,
       "ds1NearEndConfigGroup": ds1NearEndConfigGroup,
       "ds1NearEndStatisticsGroup": ds1NearEndStatisticsGroup,
       "ds1FarEndGroup": ds1FarEndGroup,
       "ds1DeprecatedGroup": ds1DeprecatedGroup,
       "ds1NearEndOptionalConfigGroup": ds1NearEndOptionalConfigGroup,
       "ds1DS2Group": ds1DS2Group,
       "ds1TransStatsGroup": ds1TransStatsGroup,
       "ds1NearEndOptionalTrapGroup": ds1NearEndOptionalTrapGroup,
       "ds1ChanMappingGroup": ds1ChanMappingGroup,
       "ds1Compliances": ds1Compliances,
       "ds1Compliance": ds1Compliance,
       "ds1MibT1PriCompliance": ds1MibT1PriCompliance,
       "ds1MibE1PriCompliance": ds1MibE1PriCompliance,
       "ds1Ds2Compliance": ds1Ds2Compliance,
       "ds1Traps": ds1Traps,
       "dsx1LineStatusChange": dsx1LineStatusChange,
       "dsx1ChanMappingTable": dsx1ChanMappingTable,
       "dsx1ChanMappingEntry": dsx1ChanMappingEntry,
       "dsx1ChanMappedIfIndex": dsx1ChanMappedIfIndex}
)
