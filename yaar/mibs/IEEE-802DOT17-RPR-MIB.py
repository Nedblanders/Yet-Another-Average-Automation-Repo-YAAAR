# SNMP MIB module (IEEE-802DOT17-RPR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IEEE-802DOT17-RPR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:30:55 2026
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

(HCPerfCurrentCount,
 HCPerfIntervalCount,
 HCPerfTotalCount) = mibBuilder.importSymbols(
    "HC-PerfHist-TC-MIB",
    "HCPerfCurrentCount",
    "HCPerfIntervalCount",
    "HCPerfTotalCount")

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ieee802dot17rprMIB = ModuleIdentity(
    (1, 0, 8802, 17, 1, 1)
)
if mibBuilder.loadTexts:
    ieee802dot17rprMIB.setRevisions(
        ("2004-04-21 12:00",)
    )
if mibBuilder.loadTexts:
    ieee802dot17rprMIB.setLastUpdated("200404211200Z")
if mibBuilder.loadTexts:
    ieee802dot17rprMIB.setOrganization("IEEE 802.17 Working Group")
if mibBuilder.loadTexts:
    ieee802dot17rprMIB.setContactInfo("stds-802-17@ieee.org")
if mibBuilder.loadTexts:
    ieee802dot17rprMIB.setDescription("The resilient packet ring MIB for IEEE 802.17. Copyright (C) IEEE802.17. This version of this MIB module is part of IEEE802.17; see the draft itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class RprSpan(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("east", 1),
          ("west", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the span interface of the RPR MAC. Each RPR span is connected to both ringlet0 and ringlet1. The east span receives from ringlet1 and transmits through ringlet0. The west span receives from ringlet0 and transmits through ringlet1."


class RprProtectionStatus(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("noRequest", 0),
          ("waitToRestore", 1),
          ("manualSwitch", 2),
          ("signalDegraded", 3),
          ("signalFailed", 4),
          ("forcedSwitch", 5))
    )
    if mibBuilder.loadTexts:
        description = "Indicates the current protection status of the RPR MAC span. The status values are (arranged in ascending priority order) : noRequest No protection request on the span, the protection status is idle. waitToRestore The condition for an automatic protection was cleared and the span is engaged in a wait to restore period. manualSwitch A user initiated manual switch (via the rprSpanProtectionCommand) on the span. signalDegraded An automatically-detected status which causes protection on a span when a media signal degrade is detected due to excessive BER. signalFailed An automatically-detected status which causes protection on a span when a media signal failure is detected. forcedSwitch A user initiated forced switch (via the rprSpanProtectionCommand) on the span."


class RprOamRinglet(TextualConvention, Integer32):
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
        *(("default", 1),
          ("ringlet0", 2),
          ("ringlet1", 3),
          ("reverseRinglet", 4))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the ringlet on which the OAM action request/response is sent/replied. The valid values for this object are: (1) Default (2) ringlet0 (3) ringlet1 (4) Reverse ringlet. The value (4) is applicable only for OAM response action."


# MIB Managed Objects in the order of their OIDs

_RprObjects_ObjectIdentity = ObjectIdentity
rprObjects = _RprObjects_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 1)
)
_RprGeneral_ObjectIdentity = ObjectIdentity
rprGeneral = _RprGeneral_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 1, 1)
)
_RprIfTable_Object = MibTable
rprIfTable = _RprIfTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    rprIfTable.setStatus("current")
if mibBuilder.loadTexts:
    rprIfTable.setDescription("The RPR interface table, extension to the ifTable. All read-write attributes in this table are non-volatile, i.e. will be retained across system reset.")
_RprIfEntry_Object = MibTableRow
rprIfEntry = _RprIfEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1)
)
rprIfEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprIfIndex"),
)
if mibBuilder.loadTexts:
    rprIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprIfEntry.setDescription("One such entry for every interface in the ifTable which has an ifType of RPR interface.")
_RprIfIndex_Type = InterfaceIndex
_RprIfIndex_Object = MibTableColumn
rprIfIndex = _RprIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 1),
    _RprIfIndex_Type()
)
rprIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprIfIndex.setDescription("The ifIndex of this RPR interface.")


class _RprIfStationsOnRing_Type(Unsigned32):
    """Custom type rprIfStationsOnRing based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_RprIfStationsOnRing_Type.__name__ = "Unsigned32"
_RprIfStationsOnRing_Object = MibTableColumn
rprIfStationsOnRing = _RprIfStationsOnRing_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 2),
    _RprIfStationsOnRing_Type()
)
rprIfStationsOnRing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfStationsOnRing.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStationsOnRing.setReference("IEEE 802.17 Subclause 11.2.4, numStations")
if mibBuilder.loadTexts:
    rprIfStationsOnRing.setDescription("The number of stations on the RPR ring. When the operStatus of the interface is down the value is 1.")


class _RprIfReversionMode_Type(TruthValue):
    """Custom type rprIfReversionMode based on TruthValue"""
    defaultValue = 1


_RprIfReversionMode_Type.__name__ = "TruthValue"
_RprIfReversionMode_Object = MibTableColumn
rprIfReversionMode = _RprIfReversionMode_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 3),
    _RprIfReversionMode_Type()
)
rprIfReversionMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfReversionMode.setStatus("current")
if mibBuilder.loadTexts:
    rprIfReversionMode.setReference("IEEE 802.17 Subclause 11.2.3, revertive")
if mibBuilder.loadTexts:
    rprIfReversionMode.setDescription("The reversion mode of the MAC, False for non-revertive True for revertive. Revertive station will return to idle state after WTR interval expires. Default value for reversion mode is true.")


class _RprIfProtectionWTR_Type(Unsigned32):
    """Custom type rprIfProtectionWTR based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_RprIfProtectionWTR_Type.__name__ = "Unsigned32"
_RprIfProtectionWTR_Object = MibTableColumn
rprIfProtectionWTR = _RprIfProtectionWTR_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 4),
    _RprIfProtectionWTR_Type()
)
rprIfProtectionWTR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfProtectionWTR.setStatus("current")
if mibBuilder.loadTexts:
    rprIfProtectionWTR.setUnits("Seconds")
if mibBuilder.loadTexts:
    rprIfProtectionWTR.setReference("IEEE 802.17 Subclause 11.2.3, wtr")
if mibBuilder.loadTexts:
    rprIfProtectionWTR.setDescription("Indicates the length of time in seconds, to remain in the protection state, after the cause of an automatic protection is removed. This mechanism prevents protection switch oscillations. Default value for WTR is 10 seconds.")


class _RprIfProtectionFastTimer_Type(Unsigned32):
    """Custom type rprIfProtectionFastTimer based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_RprIfProtectionFastTimer_Type.__name__ = "Unsigned32"
_RprIfProtectionFastTimer_Object = MibTableColumn
rprIfProtectionFastTimer = _RprIfProtectionFastTimer_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 5),
    _RprIfProtectionFastTimer_Type()
)
rprIfProtectionFastTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfProtectionFastTimer.setStatus("current")
if mibBuilder.loadTexts:
    rprIfProtectionFastTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    rprIfProtectionFastTimer.setReference("IEEE 802.17 Subclause 11.2.3, txFastTimeout")
if mibBuilder.loadTexts:
    rprIfProtectionFastTimer.setDescription("Indicates the protection messages fast timer value in 1 ms units. The fast timer is used for protection protocols. Default value for fast timer protection messages is 10 ms.")


class _RprIfProtectionSlowTimer_Type(Unsigned32):
    """Custom type rprIfProtectionSlowTimer based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200),
    )


_RprIfProtectionSlowTimer_Type.__name__ = "Unsigned32"
_RprIfProtectionSlowTimer_Object = MibTableColumn
rprIfProtectionSlowTimer = _RprIfProtectionSlowTimer_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 6),
    _RprIfProtectionSlowTimer_Type()
)
rprIfProtectionSlowTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfProtectionSlowTimer.setStatus("current")
if mibBuilder.loadTexts:
    rprIfProtectionSlowTimer.setUnits("50 milliseconds")
if mibBuilder.loadTexts:
    rprIfProtectionSlowTimer.setReference("IEEE 802.17 Subclause 11.2.3, txSlowTimeout")
if mibBuilder.loadTexts:
    rprIfProtectionSlowTimer.setDescription("Indicates the protection slow timer value in 50 ms units. The slow timer is used for topology and protection protocols. Default value for slow timer protection and topology messages is 20 units of 50 ms, i.e. 1sec.")


class _RprIfAtdTimer_Type(Unsigned32):
    """Custom type rprIfAtdTimer based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200),
    )


_RprIfAtdTimer_Type.__name__ = "Unsigned32"
_RprIfAtdTimer_Object = MibTableColumn
rprIfAtdTimer = _RprIfAtdTimer_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 7),
    _RprIfAtdTimer_Type()
)
rprIfAtdTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfAtdTimer.setStatus("current")
if mibBuilder.loadTexts:
    rprIfAtdTimer.setUnits("50 milliseconds")
if mibBuilder.loadTexts:
    rprIfAtdTimer.setReference("IEEE 802.17 Subclause 11.2.3, atdTimerTimeout")
if mibBuilder.loadTexts:
    rprIfAtdTimer.setDescription("Indicates the timer period for ATD message transmissions. Default value is 20 units of 50 ms, i.e. 1sec.")


class _RprIfKeepaliveTimeout_Type(Unsigned32):
    """Custom type rprIfKeepaliveTimeout based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 50),
    )


_RprIfKeepaliveTimeout_Type.__name__ = "Unsigned32"
_RprIfKeepaliveTimeout_Object = MibTableColumn
rprIfKeepaliveTimeout = _RprIfKeepaliveTimeout_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 8),
    _RprIfKeepaliveTimeout_Type()
)
rprIfKeepaliveTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfKeepaliveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    rprIfKeepaliveTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    rprIfKeepaliveTimeout.setReference("IEEE 802.17 Subclause 11.2.3, keepaliveTime")
if mibBuilder.loadTexts:
    rprIfKeepaliveTimeout.setDescription("Indicates the timer to declare keepalive timeout, multiples of 1 millisecond. Default value for keepalive timeout is 3 ms.")


class _RprIfFairnessAggressive_Type(TruthValue):
    """Custom type rprIfFairnessAggressive based on TruthValue"""
    defaultValue = 1


_RprIfFairnessAggressive_Type.__name__ = "TruthValue"
_RprIfFairnessAggressive_Object = MibTableColumn
rprIfFairnessAggressive = _RprIfFairnessAggressive_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 9),
    _RprIfFairnessAggressive_Type()
)
rprIfFairnessAggressive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfFairnessAggressive.setStatus("current")
if mibBuilder.loadTexts:
    rprIfFairnessAggressive.setReference("IEEE 802.17 Subclause 11.2.5, conservativeMode")
if mibBuilder.loadTexts:
    rprIfFairnessAggressive.setDescription("Indicates whether the selected RPR fairness algorithm is aggressive or conservative. If true, the selected fairness mode is aggressive. If false, the selected fairness mode is conservative. The default value for fairness aggressive is true.")
_RprIfPtqSize_Type = Unsigned32
_RprIfPtqSize_Object = MibTableColumn
rprIfPtqSize = _RprIfPtqSize_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 10),
    _RprIfPtqSize_Type()
)
rprIfPtqSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfPtqSize.setStatus("current")
if mibBuilder.loadTexts:
    rprIfPtqSize.setUnits("Bytes")
if mibBuilder.loadTexts:
    rprIfPtqSize.setReference("IEEE 802.17 Subclause 7.2.2, sizePtq")
if mibBuilder.loadTexts:
    rprIfPtqSize.setDescription("The size in bytes of the Primary Transit Queue per ringlet supported by this RPR MAC.")
_RprIfStqSize_Type = Unsigned32
_RprIfStqSize_Object = MibTableColumn
rprIfStqSize = _RprIfStqSize_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 11),
    _RprIfStqSize_Type()
)
rprIfStqSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfStqSize.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStqSize.setUnits("Bytes")
if mibBuilder.loadTexts:
    rprIfStqSize.setReference("IEEE 802.17 Subclause 7.2.2, size Stq")
if mibBuilder.loadTexts:
    rprIfStqSize.setDescription("The size in bytes of the Secondary Transit Queue per ringlet supported by this RPR MAC.")


class _RprIfSTQFullThreshold_Type(Unsigned32):
    """Custom type rprIfSTQFullThreshold based on Unsigned32"""
    defaultValue = 2


_RprIfSTQFullThreshold_Type.__name__ = "Unsigned32"
_RprIfSTQFullThreshold_Object = MibTableColumn
rprIfSTQFullThreshold = _RprIfSTQFullThreshold_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 12),
    _RprIfSTQFullThreshold_Type()
)
rprIfSTQFullThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfSTQFullThreshold.setStatus("current")
if mibBuilder.loadTexts:
    rprIfSTQFullThreshold.setUnits("MTUs")
if mibBuilder.loadTexts:
    rprIfSTQFullThreshold.setReference("IEEE 802.17 Subclause 7.2.2, stqFullThreshold")
if mibBuilder.loadTexts:
    rprIfSTQFullThreshold.setDescription("A level of STQ occupancy at or above which the STQ is almost full. This attribute specifies the full threshold location in MTU units below the STQ size. The range is [stqHighThreshold + mtuSize, sizeSTQ - mtuSize]. The default value for stqFullThreshold is sizeSTQ - 2*mtuSize.")


class _RprIfIdleThreshold_Type(Unsigned32):
    """Custom type rprIfIdleThreshold based on Unsigned32"""
    defaultValue = 1


_RprIfIdleThreshold_Type.__name__ = "Unsigned32"
_RprIfIdleThreshold_Object = MibTableColumn
rprIfIdleThreshold = _RprIfIdleThreshold_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 13),
    _RprIfIdleThreshold_Type()
)
rprIfIdleThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfIdleThreshold.setStatus("current")
if mibBuilder.loadTexts:
    rprIfIdleThreshold.setUnits("MTUs")
if mibBuilder.loadTexts:
    rprIfIdleThreshold.setReference("IEEE 802.17 Subclause 7.5.3.2, idleThreshold")
if mibBuilder.loadTexts:
    rprIfIdleThreshold.setDescription("Indicates that a MAC is experiencing an adverse rate mismatch. When the PTQ depth exceeds this value, the incoming link is considered adversely rate mismatched. This attribute specifies the idle-threshold location from the top of the PTQ buffer, in MTU size. Default value should be 1, which means (sizePTQ - mtuSize)")


class _RprIfSesThreshold_Type(Unsigned32):
    """Custom type rprIfSesThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 512),
    )


_RprIfSesThreshold_Type.__name__ = "Unsigned32"
_RprIfSesThreshold_Object = MibTableColumn
rprIfSesThreshold = _RprIfSesThreshold_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 14),
    _RprIfSesThreshold_Type()
)
rprIfSesThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfSesThreshold.setStatus("current")
if mibBuilder.loadTexts:
    rprIfSesThreshold.setReference("IEEE 802.17 Subclause 12.2.2, sesThreshold")
if mibBuilder.loadTexts:
    rprIfSesThreshold.setDescription("Indicates the number of E-RPR errors to declare a second as SES-RPR The default value is the rounded integer of 0.000001 * (lineRate * advertisementRatio).")
_RprIfWrapConfig_Type = TruthValue
_RprIfWrapConfig_Object = MibTableColumn
rprIfWrapConfig = _RprIfWrapConfig_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 15),
    _RprIfWrapConfig_Type()
)
rprIfWrapConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfWrapConfig.setStatus("current")
if mibBuilder.loadTexts:
    rprIfWrapConfig.setReference("IEEE 802.17 Subclause 11.2.5, protConfig")
if mibBuilder.loadTexts:
    rprIfWrapConfig.setDescription("Indicates the configured protection mode, steering or wrapping, in a MAC that supports both modes. If wrap configured bit is set, the station will perform wrap protection during ring failures. If the station detects another station on the ring that has a protection configuration that conflicts with its own, the station will generate a defect to higher layers. Default value for wrap preferred is false for steering only stations, and true for stations that implement wrapping.")


class _RprIfJumboFramePreferred_Type(TruthValue):
    """Custom type rprIfJumboFramePreferred based on TruthValue"""
    defaultValue = 1


_RprIfJumboFramePreferred_Type.__name__ = "TruthValue"
_RprIfJumboFramePreferred_Object = MibTableColumn
rprIfJumboFramePreferred = _RprIfJumboFramePreferred_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 16),
    _RprIfJumboFramePreferred_Type()
)
rprIfJumboFramePreferred.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfJumboFramePreferred.setStatus("current")
if mibBuilder.loadTexts:
    rprIfJumboFramePreferred.setReference("IEEE 802.17 Subclause 11.2.5, jumboPrefer")
if mibBuilder.loadTexts:
    rprIfJumboFramePreferred.setDescription("Indicates the preference of the manager to support jumbo frame in a MAC that supports jumbo frame. The station advertises the 'logical and' of rprIfJumboFramePreferred and jumbo capable bit in the rprIfMacCapability. Default value for jumbo frame preferred is true. i.e. station supports jumbo frame.")


class _RprIfMacOperModes_Type(Bits):
    """Custom type rprIfMacOperModes based on Bits"""
    namedValues = NamedValues(
        *(("strictOrder", 0),
          ("dropBadFcs", 1))
    )

_RprIfMacOperModes_Type.__name__ = "Bits"
_RprIfMacOperModes_Object = MibTableColumn
rprIfMacOperModes = _RprIfMacOperModes_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 17),
    _RprIfMacOperModes_Type()
)
rprIfMacOperModes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfMacOperModes.setStatus("current")
if mibBuilder.loadTexts:
    rprIfMacOperModes.setReference("IEEE 802.17 Subclause 6.2, forceStrict and copyBadFcs")
if mibBuilder.loadTexts:
    rprIfMacOperModes.setDescription("The summary of the Mac operational modes. if strictOrder is set, the MAC operates in strict order mode. if dropBadFcs is set, frames with bad FCS are dropped.")


class _RprIfRingOperModes_Type(Bits):
    """Custom type rprIfRingOperModes based on Bits"""
    namedValues = NamedValues(
        *(("jumboFrames", 0),
          ("wrapProtection", 1),
          ("openRing", 2))
    )

_RprIfRingOperModes_Type.__name__ = "Bits"
_RprIfRingOperModes_Object = MibTableColumn
rprIfRingOperModes = _RprIfRingOperModes_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 18),
    _RprIfRingOperModes_Type()
)
rprIfRingOperModes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfRingOperModes.setStatus("current")
if mibBuilder.loadTexts:
    rprIfRingOperModes.setReference("IEEE 802.17 Subclause 11.2.4, jumboType and topoType")
if mibBuilder.loadTexts:
    rprIfRingOperModes.setDescription("The summary of the ring operational modes collected through the topology discovery protocol. If at least one station doesn't support jumbo frames, the jumboFrame bit in this attribute is set to false. Only if all stations support jumbo frames, the bit is true. If at least one station wasn't configured to wrap, the wrap bit in this attribute is set to false. Only if all stations configured to wrap, the bit is true. If the ring doesn't complete full loop, the ring is considered openRing, with at least one detected edge.")


class _RprIfCurrentStatus_Type(Bits):
    """Custom type rprIfCurrentStatus based on Bits"""
    namedValues = NamedValues(
        *(("neighborInconsistency", 0),
          ("duplicateMac", 1),
          ("exceedMaxStations", 2))
    )

_RprIfCurrentStatus_Type.__name__ = "Bits"
_RprIfCurrentStatus_Object = MibTableColumn
rprIfCurrentStatus = _RprIfCurrentStatus_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 19),
    _RprIfCurrentStatus_Type()
)
rprIfCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    rprIfCurrentStatus.setReference("IEEE 802.17 Subclause 11.2.9, topoInconsistencyDefect, duplicateSecMacAddressDefect, and maxStationsDefect")
if mibBuilder.loadTexts:
    rprIfCurrentStatus.setDescription("Indicates the current status of the RPR interface. this attribute is used to generate alarm to the management system.")
_RprIfLastChange_Type = TimeStamp
_RprIfLastChange_Object = MibTableColumn
rprIfLastChange = _RprIfLastChange_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 20),
    _RprIfLastChange_Type()
)
rprIfLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rprIfLastChange.setDescription("The value of sysUpTime at the time when any of the following attributes changes: rprIfStationsOnRing, rprIfReversionMode, rprIfProtectionWTR, rprIfProtectionFastTimer, rprIfProtectionSlowTimer, rprIfAtdTimer, rprIfKeepaliveTimeout, rprIfFairnessAggressive, rprIfSTQFullThreshold, rprIfIdleThreshold, rprIfSesThreshold, rprIfWrapConfig, rprIfJumboFramePreferred, rprIfMacOperModes, rprIfRingOperModes, rprIfCurrentStatus contents of the rprTopoImageEntry.")
_RprIfChanges_Type = Counter32
_RprIfChanges_Object = MibTableColumn
rprIfChanges = _RprIfChanges_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 1, 1, 21),
    _RprIfChanges_Type()
)
rprIfChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfChanges.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChanges.setDescription("Indicates number of times rprIfLastChange changed. The discontinued counter value is indicated by the ifCounterDiscontinuityTime value.")
_RprIfStatsControlTable_Object = MibTable
rprIfStatsControlTable = _RprIfStatsControlTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2)
)
if mibBuilder.loadTexts:
    rprIfStatsControlTable.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlTable.setDescription("The RPR statistics management table, controls the collection, duration, clearance, and status of the MAC statistics. The usage of this table is as follows: 1. In order to clear period of counters (or all periods) of specific counting point (or all counting points) of the RPR MAC, the user should first set the rprIfStatsControlPeriodClear item to specify the period that he would like to clear, and the rprIfStatsControlCountPointClear item to specify the counting point on which he would like to perform the statistics clearance. In case that the user specified 'clearSpecificInterval' in the rprIfStatsControlPeriodClear item, the user should also set the specific interval to clear by setting rprIfStatsControlIntervalClear. After setting these items, the user can activate the clear operation by setting rprIfStatsControlCommitClear item to 'commit'. The status of the clear operation (done of failed) is indicated by the returned value of rprIfStatsControlCommitClear item. 2. Setting rprIfStatsControlPeriodClear to 'clearAllIntervals' and rprIfStatsControlCountPointClear to 'clearWest' (for example) will clear all current and previous intervals, and day counters of the west side of the RPR MAC. 3. The IntervalValidData of cleared interval should be set to false. All read-write attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprIfStatsControlEntry_Object = MibTableRow
rprIfStatsControlEntry = _RprIfStatsControlEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2, 1)
)
rprIfStatsControlEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprIfStatsControlIfIndex"),
)
if mibBuilder.loadTexts:
    rprIfStatsControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlEntry.setDescription("One such entry for every interface in the ifTable which has an ifType of RPR interface.")
_RprIfStatsControlIfIndex_Type = InterfaceIndex
_RprIfStatsControlIfIndex_Object = MibTableColumn
rprIfStatsControlIfIndex = _RprIfStatsControlIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2, 1, 1),
    _RprIfStatsControlIfIndex_Type()
)
rprIfStatsControlIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprIfStatsControlIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprIfStatsControlIfIndex.setDescription("The ifIndex of this RPR interface.")


class _RprIfStatsControlPeriodClear_Type(Integer32):
    """Custom type rprIfStatsControlPeriodClear based on Integer32"""
    defaultValue = 1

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
        *(("idle", 1),
          ("clearAllIntervals", 2),
          ("clearCurrent", 3),
          ("clearIntervals", 4),
          ("clearSpecificInterval", 5))
    )


_RprIfStatsControlPeriodClear_Type.__name__ = "Integer32"
_RprIfStatsControlPeriodClear_Object = MibTableColumn
rprIfStatsControlPeriodClear = _RprIfStatsControlPeriodClear_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2, 1, 2),
    _RprIfStatsControlPeriodClear_Type()
)
rprIfStatsControlPeriodClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfStatsControlPeriodClear.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlPeriodClear.setDescription("This attribute allows for some or all of the interval statistics for this RPR MAC to be cleared. It does not affect the values of the running counters or the counter values reported through the interface MIB. clearSpecificInterval clears the interval indicated by rprIfStatsControlIntervalClear. Default value for period clear is idle.")


class _RprIfStatsControlCountPointClear_Type(Integer32):
    """Custom type rprIfStatsControlCountPointClear based on Integer32"""
    defaultValue = 1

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
        *(("clearAll", 1),
          ("clearWest", 2),
          ("clearEast", 3),
          ("clearClient", 4))
    )


_RprIfStatsControlCountPointClear_Type.__name__ = "Integer32"
_RprIfStatsControlCountPointClear_Object = MibTableColumn
rprIfStatsControlCountPointClear = _RprIfStatsControlCountPointClear_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2, 1, 3),
    _RprIfStatsControlCountPointClear_Type()
)
rprIfStatsControlCountPointClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfStatsControlCountPointClear.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlCountPointClear.setDescription("This attribute allows for a specific counting point of the RPR MAC or all of the RPR MAC counting points to be cleared on rprIfStatsControlPeriodClear request. Default value for Interface to clear is clearAll, i.e. clear statistics of all interfaces.")


class _RprIfStatsControlIntervalClear_Type(Unsigned32):
    """Custom type rprIfStatsControlIntervalClear based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_RprIfStatsControlIntervalClear_Type.__name__ = "Unsigned32"
_RprIfStatsControlIntervalClear_Object = MibTableColumn
rprIfStatsControlIntervalClear = _RprIfStatsControlIntervalClear_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2, 1, 4),
    _RprIfStatsControlIntervalClear_Type()
)
rprIfStatsControlIntervalClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfStatsControlIntervalClear.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlIntervalClear.setDescription("The statistics interval number to clear. The interval identified by 1 is the most recently completed 15 minute interval, and interval identified by N is the interval immediately preceding the one identified by N-1. Setting rprIfStatsControlPeriodClear to clearSpecificInterval will clear the interval that is indicated by this object.")


class _RprIfStatsControlCommitClear_Type(Integer32):
    """Custom type rprIfStatsControlCommitClear based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("commit", 1),
          ("commitDone", 2),
          ("commitFailed", 3))
    )


_RprIfStatsControlCommitClear_Type.__name__ = "Integer32"
_RprIfStatsControlCommitClear_Object = MibTableColumn
rprIfStatsControlCommitClear = _RprIfStatsControlCommitClear_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2, 1, 5),
    _RprIfStatsControlCommitClear_Type()
)
rprIfStatsControlCommitClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprIfStatsControlCommitClear.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlCommitClear.setDescription("Sends a commit with input parameters to specify the Period (rprIfStatsControlPeriodClear), count point (rprIfStatsControlCountPointClear) and specific interval (rprIfStatsControlIntervalClear) to clear. If the clear operation succeeds this attribute will have the value commitDone(2) when read. If the clear operation fails this attribute will have the value commitFailed(3) when read.")


class _RprIfStatsControlTimeElapsed_Type(Unsigned32):
    """Custom type rprIfStatsControlTimeElapsed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_RprIfStatsControlTimeElapsed_Type.__name__ = "Unsigned32"
_RprIfStatsControlTimeElapsed_Object = MibTableColumn
rprIfStatsControlTimeElapsed = _RprIfStatsControlTimeElapsed_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2, 1, 6),
    _RprIfStatsControlTimeElapsed_Type()
)
rprIfStatsControlTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfStatsControlTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlTimeElapsed.setUnits("Seconds")
if mibBuilder.loadTexts:
    rprIfStatsControlTimeElapsed.setDescription("The number of seconds, including partial seconds, that have elapsed since the beginning of the current measurement interval. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _RprIfStatsControlValidIntervals_Type(Unsigned32):
    """Custom type rprIfStatsControlValidIntervals based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_RprIfStatsControlValidIntervals_Type.__name__ = "Unsigned32"
_RprIfStatsControlValidIntervals_Object = MibTableColumn
rprIfStatsControlValidIntervals = _RprIfStatsControlValidIntervals_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 2, 1, 7),
    _RprIfStatsControlValidIntervals_Type()
)
rprIfStatsControlValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfStatsControlValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlValidIntervals.setDescription("The number of previous 15-minute intervals for which data was collected. An RPR interface must be capable of supporting at least n intervals. The minimum value of n is 4. The default of n is 32. The maximum value of n is 96. The value will be <n> unless the measurement was (re-)started within the last (<n>*15) minutes, in which case the value will be the number of complete 15 minute intervals for which the agent has at least some data. In certain cases (e.g., in the case where the agent is a proxy) it is possible that some intervals are unavailable. In this case, this interval is the maximum interval number for which data is available. ")
_RprSpanTable_Object = MibTable
rprSpanTable = _RprSpanTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3)
)
if mibBuilder.loadTexts:
    rprSpanTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanTable.setDescription("The RPR interface Span table. All read-write attributes in this table are non-volatile, i.e. will be retained across system reset.")
_RprSpanEntry_Object = MibTableRow
rprSpanEntry = _RprSpanEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3, 1)
)
rprSpanEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanId"),
)
if mibBuilder.loadTexts:
    rprSpanEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanEntry.setDescription("One such entry for every span of an RPR interface.")
_RprSpanIfIndex_Type = InterfaceIndex
_RprSpanIfIndex_Object = MibTableColumn
rprSpanIfIndex = _RprSpanIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3, 1, 1),
    _RprSpanIfIndex_Type()
)
rprSpanIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprSpanIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanId_Type = RprSpan
_RprSpanId_Object = MibTableColumn
rprSpanId = _RprSpanId_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3, 1, 2),
    _RprSpanId_Type()
)
rprSpanId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanId.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanId.setReference("IEEE 802.17 Subclause 7.2.2, myRi")
if mibBuilder.loadTexts:
    rprSpanId.setDescription("Indicates the span interface of the RPR MAC. Each RPR span is connected to both ringlet0 and ringlet1. The east span receives from ringlet1 and transmits through ringlet0. The west span receives from ringlet0 and transmits through ringlet1.")
_RprSpanLowerLayerIfIndex_Type = InterfaceIndexOrZero
_RprSpanLowerLayerIfIndex_Object = MibTableColumn
rprSpanLowerLayerIfIndex = _RprSpanLowerLayerIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3, 1, 3),
    _RprSpanLowerLayerIfIndex_Type()
)
rprSpanLowerLayerIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanLowerLayerIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanLowerLayerIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprSpanLowerLayerIfIndex.setDescription("The ifIndex of interface which is below the RPR layer in this span. A value of zero indicates an interface index that has yet to be determined")
_RprSpanTotalRingletReservedRate_Type = Unsigned32
_RprSpanTotalRingletReservedRate_Object = MibTableColumn
rprSpanTotalRingletReservedRate = _RprSpanTotalRingletReservedRate_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3, 1, 4),
    _RprSpanTotalRingletReservedRate_Type()
)
rprSpanTotalRingletReservedRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanTotalRingletReservedRate.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanTotalRingletReservedRate.setUnits("Mb/s")
if mibBuilder.loadTexts:
    rprSpanTotalRingletReservedRate.setReference("IEEE 802.17 Subclause 11.2.4, unreservedRate")
if mibBuilder.loadTexts:
    rprSpanTotalRingletReservedRate.setDescription("The total reserved subclassA0 bandwidth on the ringlet. This variable is used by the fairness module to determine the total reclaimable bandwidth.")


class _RprSpanCurrentStatus_Type(Bits):
    """Custom type rprSpanCurrentStatus based on Bits"""
    namedValues = NamedValues(
        *(("keepAliveTimeout", 0),
          ("miscabling", 1),
          ("phyLinkDegrade", 2),
          ("phyLinkFail", 3))
    )

_RprSpanCurrentStatus_Type.__name__ = "Bits"
_RprSpanCurrentStatus_Object = MibTableColumn
rprSpanCurrentStatus = _RprSpanCurrentStatus_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3, 1, 5),
    _RprSpanCurrentStatus_Type()
)
rprSpanCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentStatus.setReference("IEEE 802.17 Subclause 11.2.3, keepaliveTime, 11.2.9, miscablingDefect, and 8.2.3.2, LINK_STATUS")
if mibBuilder.loadTexts:
    rprSpanCurrentStatus.setDescription("Indicates the current status of the RPR span. this attribute is used to generate alarm to the management system.")
_RprSpanLastChange_Type = TimeStamp
_RprSpanLastChange_Object = MibTableColumn
rprSpanLastChange = _RprSpanLastChange_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3, 1, 6),
    _RprSpanLastChange_Type()
)
rprSpanLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanLastChange.setDescription("The value of sysUpTime at the time when any of the following attributes changes: rprSpanCurrentStatus, rprSpanProtectionNeighborValid, rprSpanProtectionHoldOffTimer, rprSpanProtectionCommand, rprSpanProtectionCount.")
_RprSpanChanges_Type = Counter32
_RprSpanChanges_Object = MibTableColumn
rprSpanChanges = _RprSpanChanges_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 3, 1, 7),
    _RprSpanChanges_Type()
)
rprSpanChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanChanges.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanChanges.setDescription("Indicates number of times rprSpanLastChange changed. The discontinued counter value is indicated by the ifCounterDiscontinuityTime value.")
_RprSpanProtectionTable_Object = MibTable
rprSpanProtectionTable = _RprSpanProtectionTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4)
)
if mibBuilder.loadTexts:
    rprSpanProtectionTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionTable.setDescription("The RPR interface Span protection management table. All read-write attributes in this table are non-volatile, i.e. will be retained across system reset.")
_RprSpanProtectionEntry_Object = MibTableRow
rprSpanProtectionEntry = _RprSpanProtectionEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1)
)
rprSpanProtectionEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanProtectionIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanProtectionSpan"),
)
if mibBuilder.loadTexts:
    rprSpanProtectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionEntry.setDescription("One such entry for every span of an RPR interface.")
_RprSpanProtectionIfIndex_Type = InterfaceIndex
_RprSpanProtectionIfIndex_Object = MibTableColumn
rprSpanProtectionIfIndex = _RprSpanProtectionIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1, 1),
    _RprSpanProtectionIfIndex_Type()
)
rprSpanProtectionIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanProtectionIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprSpanProtectionIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanProtectionSpan_Type = RprSpan
_RprSpanProtectionSpan_Object = MibTableColumn
rprSpanProtectionSpan = _RprSpanProtectionSpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1, 2),
    _RprSpanProtectionSpan_Type()
)
rprSpanProtectionSpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanProtectionSpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionSpan.setReference("IEEE 802.17 Subclause 7.2.2. myRi")
if mibBuilder.loadTexts:
    rprSpanProtectionSpan.setDescription("The Span for this entry.")
_RprSpanProtectionNeighborValid_Type = TruthValue
_RprSpanProtectionNeighborValid_Object = MibTableColumn
rprSpanProtectionNeighborValid = _RprSpanProtectionNeighborValid_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1, 3),
    _RprSpanProtectionNeighborValid_Type()
)
rprSpanProtectionNeighborValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanProtectionNeighborValid.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionNeighborValid.setReference("IEEE 802.17 Subclause 11.2.5, lastNeighborMac")
if mibBuilder.loadTexts:
    rprSpanProtectionNeighborValid.setDescription("Indicates whether the neighbor address is active or former. true value for active, false for former")


class _RprSpanProtectionHoldOffTimer_Type(Unsigned32):
    """Custom type rprSpanProtectionHoldOffTimer based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_RprSpanProtectionHoldOffTimer_Type.__name__ = "Unsigned32"
_RprSpanProtectionHoldOffTimer_Object = MibTableColumn
rprSpanProtectionHoldOffTimer = _RprSpanProtectionHoldOffTimer_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1, 4),
    _RprSpanProtectionHoldOffTimer_Type()
)
rprSpanProtectionHoldOffTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprSpanProtectionHoldOffTimer.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionHoldOffTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    rprSpanProtectionHoldOffTimer.setReference("IEEE 802.17 Subclause 11.2.3, holdOffTimeout")
if mibBuilder.loadTexts:
    rprSpanProtectionHoldOffTimer.setDescription("The period that RPR gives to lower layer to perform protection, before it activates its protection mechanism. Default value of hold off timer is 0.")


class _RprSpanProtectionCommand_Type(Integer32):
    """Custom type rprSpanProtectionCommand based on Integer32"""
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
        *(("idle", 1),
          ("manualSwitch", 2),
          ("forcedSwitch", 3))
    )


_RprSpanProtectionCommand_Type.__name__ = "Integer32"
_RprSpanProtectionCommand_Object = MibTableColumn
rprSpanProtectionCommand = _RprSpanProtectionCommand_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1, 5),
    _RprSpanProtectionCommand_Type()
)
rprSpanProtectionCommand.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprSpanProtectionCommand.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionCommand.setReference("IEEE 802.17 Subclause 11.2.3, adminRequestProtection")
if mibBuilder.loadTexts:
    rprSpanProtectionCommand.setDescription("The protection mode requested by management for the local station that can affect the protection status of the RPR station, according to the set of rules describing the RPR protection. When read, this object returns the last command written unless it has been preempted, or idle if no command has been written to this interface span since initialization. There is no pending of commands, that is if a command has been preempted by a failure, when the failure clears the command is not executed. If the command cannot be executed because an equal or \\ higher priority request is in effect, an error is returned. writing idle to a span that has no pending protection command, has no affect. An idle clears an active WTR state. The protection commands (arranged in ascending priority order) are: idle This command clears the protection for the specified interface span. This value should be returned by a read request when no protection command has been written to the object. manualSwitch A protection command on each end of a specified span. This command doesn't have precedence over automatic protection, and therefore it can't preempt an existing automatic protection request. forcedSwitch A command on each end of a specified span. This command has precedence over automatic protection, and therefore it can preempt an existing automatic protection request. Default value of protection command is idle.")
_RprSpanProtectionCount_Type = Counter32
_RprSpanProtectionCount_Object = MibTableColumn
rprSpanProtectionCount = _RprSpanProtectionCount_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1, 6),
    _RprSpanProtectionCount_Type()
)
rprSpanProtectionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanProtectionCount.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionCount.setReference("IEEE 802.17 Subclause 11.6.5.5, IndicateEdgeState()")
if mibBuilder.loadTexts:
    rprSpanProtectionCount.setDescription("The number of transitions from idle state to active protection state. The discontinued counter value is indicated by the ifCounterDiscontinuityTime value.")
_RprSpanProtectionDuration_Type = Counter32
_RprSpanProtectionDuration_Object = MibTableColumn
rprSpanProtectionDuration = _RprSpanProtectionDuration_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1, 7),
    _RprSpanProtectionDuration_Type()
)
rprSpanProtectionDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanProtectionDuration.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    rprSpanProtectionDuration.setReference("IEEE 802.17 Subclause 11.6.5.5, IndicateEdgeState()")
if mibBuilder.loadTexts:
    rprSpanProtectionDuration.setDescription("The total amount of time protection was active on the span interface. The discontinued counter value is indicated by the ifCounterDiscontinuityTime value.")
_RprSpanProtectionLastActivationTime_Type = TimeStamp
_RprSpanProtectionLastActivationTime_Object = MibTableColumn
rprSpanProtectionLastActivationTime = _RprSpanProtectionLastActivationTime_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 4, 1, 8),
    _RprSpanProtectionLastActivationTime_Type()
)
rprSpanProtectionLastActivationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanProtectionLastActivationTime.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionLastActivationTime.setReference("IEEE 802.17 Subclause 11.6.5.5, IndicateEdgeState()")
if mibBuilder.loadTexts:
    rprSpanProtectionLastActivationTime.setDescription("The value of sysUpTime at the time of the last protection activation.")
_RprIfChangeSummaryObject_ObjectIdentity = ObjectIdentity
rprIfChangeSummaryObject = _RprIfChangeSummaryObject_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 1, 1, 5)
)
_RprIfChangeSummaryNumInterfaces_Type = Unsigned32
_RprIfChangeSummaryNumInterfaces_Object = MibScalar
rprIfChangeSummaryNumInterfaces = _RprIfChangeSummaryNumInterfaces_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 5, 1),
    _RprIfChangeSummaryNumInterfaces_Type()
)
rprIfChangeSummaryNumInterfaces.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfChangeSummaryNumInterfaces.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChangeSummaryNumInterfaces.setDescription("Number of RPR interfaces on this device.")
_RprIfChangeSummaryIfLastChange_Type = TimeStamp
_RprIfChangeSummaryIfLastChange_Object = MibScalar
rprIfChangeSummaryIfLastChange = _RprIfChangeSummaryIfLastChange_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 5, 2),
    _RprIfChangeSummaryIfLastChange_Type()
)
rprIfChangeSummaryIfLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfChangeSummaryIfLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChangeSummaryIfLastChange.setDescription("Latest timestamp when any instance of rprIfLastChange changed.")
_RprIfChangeSummaryIfChanges_Type = Counter32
_RprIfChangeSummaryIfChanges_Object = MibScalar
rprIfChangeSummaryIfChanges = _RprIfChangeSummaryIfChanges_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 5, 3),
    _RprIfChangeSummaryIfChanges_Type()
)
rprIfChangeSummaryIfChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfChangeSummaryIfChanges.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChangeSummaryIfChanges.setDescription("Number of times any instance of rprIfChanges changed. The discontinued counter value is indicated by the ifCounterDiscontinuityTime value.")
_RprIfChangeSummarySpanLastChange_Type = TimeStamp
_RprIfChangeSummarySpanLastChange_Object = MibScalar
rprIfChangeSummarySpanLastChange = _RprIfChangeSummarySpanLastChange_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 5, 4),
    _RprIfChangeSummarySpanLastChange_Type()
)
rprIfChangeSummarySpanLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfChangeSummarySpanLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChangeSummarySpanLastChange.setDescription("Latest timestamp when any instance of rprSpanLastChange changed.")
_RprIfChangeSummarySpanChanges_Type = Counter32
_RprIfChangeSummarySpanChanges_Object = MibScalar
rprIfChangeSummarySpanChanges = _RprIfChangeSummarySpanChanges_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 5, 5),
    _RprIfChangeSummarySpanChanges_Type()
)
rprIfChangeSummarySpanChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfChangeSummarySpanChanges.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChangeSummarySpanChanges.setDescription("Number of times any instance of rprSpanChanges changed. The discontinued counter value is indicated by the ifCounterDiscontinuityTime value.")
_RprIfChangeSummaryFairnessLastChange_Type = TimeStamp
_RprIfChangeSummaryFairnessLastChange_Object = MibScalar
rprIfChangeSummaryFairnessLastChange = _RprIfChangeSummaryFairnessLastChange_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 5, 6),
    _RprIfChangeSummaryFairnessLastChange_Type()
)
rprIfChangeSummaryFairnessLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfChangeSummaryFairnessLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChangeSummaryFairnessLastChange.setDescription("Latest timestamp when any instance of rprFairnessLastChange changed.")
_RprIfChangeSummaryFairnessChanges_Type = Counter32
_RprIfChangeSummaryFairnessChanges_Object = MibScalar
rprIfChangeSummaryFairnessChanges = _RprIfChangeSummaryFairnessChanges_Object(
    (1, 0, 8802, 17, 1, 1, 1, 1, 5, 7),
    _RprIfChangeSummaryFairnessChanges_Type()
)
rprIfChangeSummaryFairnessChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprIfChangeSummaryFairnessChanges.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChangeSummaryFairnessChanges.setDescription("Number of times any instance of rprFairnessChanges changed. The discontinued counter value is indicated by the ifCounterDiscontinuityTime value.")
_RprProtocols_ObjectIdentity = ObjectIdentity
rprProtocols = _RprProtocols_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 1, 2)
)
_RprTopoImageTable_Object = MibTable
rprTopoImageTable = _RprTopoImageTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    rprTopoImageTable.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageTable.setDescription("A topology map that details the list of stations on the RPR ringlets. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprTopoImageEntry_Object = MibTableRow
rprTopoImageEntry = _RprTopoImageEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1)
)
rprTopoImageEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprTopoImageIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprTopoImageMacAddress"),
)
if mibBuilder.loadTexts:
    rprTopoImageEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageEntry.setDescription("Each entry contains information specific to a particular station on the ring. The table has at least one entry for the station itself, this entry indicates zero hops on each ringlet.")
_RprTopoImageIfIndex_Type = InterfaceIndex
_RprTopoImageIfIndex_Object = MibTableColumn
rprTopoImageIfIndex = _RprTopoImageIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 1),
    _RprTopoImageIfIndex_Type()
)
rprTopoImageIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprTopoImageIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprTopoImageIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprTopoImageMacAddress_Type = MacAddress
_RprTopoImageMacAddress_Object = MibTableColumn
rprTopoImageMacAddress = _RprTopoImageMacAddress_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 2),
    _RprTopoImageMacAddress_Type()
)
rprTopoImageMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprTopoImageMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageMacAddress.setReference("IEEE 802.17 Subclause 11.2.6, macAddress")
if mibBuilder.loadTexts:
    rprTopoImageMacAddress.setDescription("The 48-bit MAC address of the station.")
_RprTopoImageSecMacAddress1_Type = MacAddress
_RprTopoImageSecMacAddress1_Object = MibTableColumn
rprTopoImageSecMacAddress1 = _RprTopoImageSecMacAddress1_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 3),
    _RprTopoImageSecMacAddress1_Type()
)
rprTopoImageSecMacAddress1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageSecMacAddress1.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageSecMacAddress1.setReference("IEEE 802.17 Subclause 11.2.6, secMac")
if mibBuilder.loadTexts:
    rprTopoImageSecMacAddress1.setDescription("The 48-bit first secondary MAC address of the station. Default and unused value is FF:FF:FF:FF:FF:FF")
_RprTopoImageSecMacAddress2_Type = MacAddress
_RprTopoImageSecMacAddress2_Object = MibTableColumn
rprTopoImageSecMacAddress2 = _RprTopoImageSecMacAddress2_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 4),
    _RprTopoImageSecMacAddress2_Type()
)
rprTopoImageSecMacAddress2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageSecMacAddress2.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageSecMacAddress2.setReference("IEEE 802.17 Subclause 11.2.6, secMac")
if mibBuilder.loadTexts:
    rprTopoImageSecMacAddress2.setDescription("The 48-bit second secondary MAC address of the station. Default and unused value is FF:FF:FF:FF:FF:FF")
_RprTopoImageStationIfIndex_Type = InterfaceIndex
_RprTopoImageStationIfIndex_Object = MibTableColumn
rprTopoImageStationIfIndex = _RprTopoImageStationIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 5),
    _RprTopoImageStationIfIndex_Type()
)
rprTopoImageStationIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageStationIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageStationIfIndex.setReference("IEEE 802.17 Subclause 11.2.6, interfaceIndex")
if mibBuilder.loadTexts:
    rprTopoImageStationIfIndex.setDescription("The station ifIndex.")
_RprTopoImageStationName_Type = SnmpAdminString
_RprTopoImageStationName_Object = MibTableColumn
rprTopoImageStationName = _RprTopoImageStationName_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 6),
    _RprTopoImageStationName_Type()
)
rprTopoImageStationName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageStationName.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageStationName.setReference("IEEE 802.17 Subclause 11.2.6, stationName")
if mibBuilder.loadTexts:
    rprTopoImageStationName.setDescription("The operator assigned station name.")
_RprTopoImageInetAddressType_Type = InetAddressType
_RprTopoImageInetAddressType_Object = MibTableColumn
rprTopoImageInetAddressType = _RprTopoImageInetAddressType_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 7),
    _RprTopoImageInetAddressType_Type()
)
rprTopoImageInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageInetAddressType.setReference("IEEE 802.17 Subclause 11.2.6, managementAddressType")
if mibBuilder.loadTexts:
    rprTopoImageInetAddressType.setDescription("Denotes the address type of the station INET address It should be set to 'unknown' if station INET address is not known.")
_RprTopoImageInetAddress_Type = InetAddress
_RprTopoImageInetAddress_Object = MibTableColumn
rprTopoImageInetAddress = _RprTopoImageInetAddress_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 8),
    _RprTopoImageInetAddress_Type()
)
rprTopoImageInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageInetAddress.setReference("IEEE 802.17 Subclause 11.2.6, managementIpAddr")
if mibBuilder.loadTexts:
    rprTopoImageInetAddress.setDescription("This object contains the value of of the station IP (v4 or V6) address. The format of this address is specified by the value of the corresponding rprTopoImageInetAddressType object. If the address type is unknown, then this object contains the zero-length OCTET-STRING.")


class _RprTopoImageCapability_Type(Bits):
    """Custom type rprTopoImageCapability based on Bits"""
    namedValues = NamedValues(
        *(("jumboFrames", 0),
          ("wrapProtection", 1),
          ("supportsConservativeFairness", 2))
    )

_RprTopoImageCapability_Type.__name__ = "Bits"
_RprTopoImageCapability_Object = MibTableColumn
rprTopoImageCapability = _RprTopoImageCapability_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 9),
    _RprTopoImageCapability_Type()
)
rprTopoImageCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageCapability.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageCapability.setReference("IEEE 802.17 Subclause 11.2.6, jumboPrefer, protConfig, and conservativeMode")
if mibBuilder.loadTexts:
    rprTopoImageCapability.setDescription("Indicates the capabilities that the MAC supports. jumboFrames - Indicates whether the MAC capable of receiving, transmitting and transiting jumbo frames. wrapProtection - Indicates whether the MAC configured to wrap protection. supportsConservativeFairness - indicates the MAC supports conservative fairness algorithm.")
_RprTopoImageRinglet0Hops_Type = Integer32
_RprTopoImageRinglet0Hops_Object = MibTableColumn
rprTopoImageRinglet0Hops = _RprTopoImageRinglet0Hops_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 10),
    _RprTopoImageRinglet0Hops_Type()
)
rprTopoImageRinglet0Hops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageRinglet0Hops.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageRinglet0Hops.setReference("IEEE 802.17 Subclause 11.2.6, hops")
if mibBuilder.loadTexts:
    rprTopoImageRinglet0Hops.setDescription("The number of hops to this station through ringlet0. The self station is indicated with zero hops. A non reachable station is indicated with -1 value.")
_RprTopoImageRinglet0ReservedRate_Type = Unsigned32
_RprTopoImageRinglet0ReservedRate_Object = MibTableColumn
rprTopoImageRinglet0ReservedRate = _RprTopoImageRinglet0ReservedRate_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 11),
    _RprTopoImageRinglet0ReservedRate_Type()
)
rprTopoImageRinglet0ReservedRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageRinglet0ReservedRate.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageRinglet0ReservedRate.setUnits("Mb/s")
if mibBuilder.loadTexts:
    rprTopoImageRinglet0ReservedRate.setReference("IEEE 802.17 Subclause 11.2.6, reservedRate")
if mibBuilder.loadTexts:
    rprTopoImageRinglet0ReservedRate.setDescription("The amount of A0 traffic that this station adds on ringlet0, in Mb/s units.")
_RprTopoImageRinglet1Hops_Type = Integer32
_RprTopoImageRinglet1Hops_Object = MibTableColumn
rprTopoImageRinglet1Hops = _RprTopoImageRinglet1Hops_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 12),
    _RprTopoImageRinglet1Hops_Type()
)
rprTopoImageRinglet1Hops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageRinglet1Hops.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageRinglet1Hops.setReference("IEEE 802.17 Subclause 11.2.6, hops")
if mibBuilder.loadTexts:
    rprTopoImageRinglet1Hops.setDescription("The number of hops to this station through ringlet1. The self station is indicated with zero hops. A non reachable station is indicated with -1 value.")
_RprTopoImageRinglet1ReservedRate_Type = Unsigned32
_RprTopoImageRinglet1ReservedRate_Object = MibTableColumn
rprTopoImageRinglet1ReservedRate = _RprTopoImageRinglet1ReservedRate_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 13),
    _RprTopoImageRinglet1ReservedRate_Type()
)
rprTopoImageRinglet1ReservedRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageRinglet1ReservedRate.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageRinglet1ReservedRate.setUnits("Mb/s")
if mibBuilder.loadTexts:
    rprTopoImageRinglet1ReservedRate.setReference("IEEE 802.17 Subclause 11.2.6, reservedRate")
if mibBuilder.loadTexts:
    rprTopoImageRinglet1ReservedRate.setDescription("The amount of A0 traffic that this station adds on ringlet1, in Mb/s units.")
_RprTopoImageWestProtectionStatus_Type = RprProtectionStatus
_RprTopoImageWestProtectionStatus_Object = MibTableColumn
rprTopoImageWestProtectionStatus = _RprTopoImageWestProtectionStatus_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 14),
    _RprTopoImageWestProtectionStatus_Type()
)
rprTopoImageWestProtectionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageWestProtectionStatus.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageWestProtectionStatus.setReference("IEEE 802.17 Subclause 11.2.6, spanProtState")
if mibBuilder.loadTexts:
    rprTopoImageWestProtectionStatus.setDescription("The current protection status of the West span.")


class _RprTopoImageWestWeight_Type(Unsigned32):
    """Custom type rprTopoImageWestWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_RprTopoImageWestWeight_Type.__name__ = "Unsigned32"
_RprTopoImageWestWeight_Object = MibTableColumn
rprTopoImageWestWeight = _RprTopoImageWestWeight_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 15),
    _RprTopoImageWestWeight_Type()
)
rprTopoImageWestWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageWestWeight.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageWestWeight.setReference("IEEE 802.17 Subclause 11.2.6, weight")
if mibBuilder.loadTexts:
    rprTopoImageWestWeight.setDescription("The weight of the station on the west span. used for weighted fairness.")
_RprTopoImageEastProtectionStatus_Type = RprProtectionStatus
_RprTopoImageEastProtectionStatus_Object = MibTableColumn
rprTopoImageEastProtectionStatus = _RprTopoImageEastProtectionStatus_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 16),
    _RprTopoImageEastProtectionStatus_Type()
)
rprTopoImageEastProtectionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageEastProtectionStatus.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageEastProtectionStatus.setReference("IEEE 802.17 Subclause 11.2.6, spanProtState")
if mibBuilder.loadTexts:
    rprTopoImageEastProtectionStatus.setDescription("The current protection status of the east span.")


class _RprTopoImageEastWeight_Type(Unsigned32):
    """Custom type rprTopoImageEastWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_RprTopoImageEastWeight_Type.__name__ = "Unsigned32"
_RprTopoImageEastWeight_Object = MibTableColumn
rprTopoImageEastWeight = _RprTopoImageEastWeight_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 17),
    _RprTopoImageEastWeight_Type()
)
rprTopoImageEastWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageEastWeight.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageEastWeight.setReference("IEEE 802.17 Subclause 11.2.6, weight")
if mibBuilder.loadTexts:
    rprTopoImageEastWeight.setDescription("The weight of the station on the east span. Used for weighted fairness.")


class _RprTopoImageStatus_Type(Bits):
    """Custom type rprTopoImageStatus based on Bits"""
    namedValues = NamedValues(
        *(("reachableRinglet0", 0),
          ("reachableRinglet1", 1),
          ("wrapActiveWest", 2),
          ("wrapActiveEast", 3),
          ("receivedBadFcs", 4),
          ("receivedMultichokeFairness", 5))
    )

_RprTopoImageStatus_Type.__name__ = "Bits"
_RprTopoImageStatus_Object = MibTableColumn
rprTopoImageStatus = _RprTopoImageStatus_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 1, 1, 18),
    _RprTopoImageStatus_Type()
)
rprTopoImageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprTopoImageStatus.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoImageStatus.setReference("IEEE 802.17 Subclause 11.2.6, reachable, protConfig, spanProtState, badFcsUser, and multichokeUser")
if mibBuilder.loadTexts:
    rprTopoImageStatus.setDescription("Status of the station, the reachability of station through ringlet0 and ringlet1, wrap active on the station spans, events of reception frames with bad FCS, events of reception multichoke fairness frames.")
_RprFairnessTable_Object = MibTable
rprFairnessTable = _RprFairnessTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    rprFairnessTable.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessTable.setDescription("A table of RPR Fairness per RPR span. All read-write attributes in this table are non-volatile, i.e. will be retained across system reset.")
_RprFairnessEntry_Object = MibTableRow
rprFairnessEntry = _RprFairnessEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1)
)
rprFairnessEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprFairnessIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprFairnessRinglet"),
)
if mibBuilder.loadTexts:
    rprFairnessEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessEntry.setDescription("A fairness parameters for a particular ringlet of the an RPR interface.")
_RprFairnessIfIndex_Type = InterfaceIndex
_RprFairnessIfIndex_Object = MibTableColumn
rprFairnessIfIndex = _RprFairnessIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 1),
    _RprFairnessIfIndex_Type()
)
rprFairnessIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprFairnessIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprFairnessIfIndex.setDescription("The ifIndex of this RPR interface.")


class _RprFairnessRinglet_Type(Integer32):
    """Custom type rprFairnessRinglet based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ringlet0", 1),
          ("ringlet1", 2))
    )


_RprFairnessRinglet_Type.__name__ = "Integer32"
_RprFairnessRinglet_Object = MibTableColumn
rprFairnessRinglet = _RprFairnessRinglet_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 2),
    _RprFairnessRinglet_Type()
)
rprFairnessRinglet.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprFairnessRinglet.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessRinglet.setReference("IEEE 802.17 Subclause 7.2.2, myRi")
if mibBuilder.loadTexts:
    rprFairnessRinglet.setDescription("The ringlet for which this row contains information. ringlet0 is the transmission of the east span and the reception of the west span, ringlet1 is the transmission of the west span and the reception of the east span")


class _RprFairnessRingletWeight_Type(Unsigned32):
    """Custom type rprFairnessRingletWeight based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_RprFairnessRingletWeight_Type.__name__ = "Unsigned32"
_RprFairnessRingletWeight_Object = MibTableColumn
rprFairnessRingletWeight = _RprFairnessRingletWeight_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 3),
    _RprFairnessRingletWeight_Type()
)
rprFairnessRingletWeight.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessRingletWeight.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessRingletWeight.setReference("IEEE 802.17 Subclause 10.2.2, localWeight")
if mibBuilder.loadTexts:
    rprFairnessRingletWeight.setDescription("Weight assigned to fairness to permit the scaling of fair rate values among stations on the ringlet. This allows one station to use a larger share of available capacity than another station without violating fairness principles. The allowed range is [1, 255]. The default value is 1.")


class _RprFairnessReservedRate_Type(Unsigned32):
    """Custom type rprFairnessReservedRate based on Unsigned32"""
    defaultValue = 0


_RprFairnessReservedRate_Type.__name__ = "Unsigned32"
_RprFairnessReservedRate_Object = MibTableColumn
rprFairnessReservedRate = _RprFairnessReservedRate_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 4),
    _RprFairnessReservedRate_Type()
)
rprFairnessReservedRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessReservedRate.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessReservedRate.setUnits("Mb/s")
if mibBuilder.loadTexts:
    rprFairnessReservedRate.setReference("IEEE 802.17 Subclause 11.2.4, reservedRate")
if mibBuilder.loadTexts:
    rprFairnessReservedRate.setDescription("The amount of A0 traffic that this station adds that ringlet, in Mb/s units. Default value for A0 reserved rate is 0 Mb/s.")
_RprFairnessMaxAllowed_Type = Unsigned32
_RprFairnessMaxAllowed_Object = MibTableColumn
rprFairnessMaxAllowed = _RprFairnessMaxAllowed_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 5),
    _RprFairnessMaxAllowed_Type()
)
rprFairnessMaxAllowed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessMaxAllowed.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessMaxAllowed.setUnits("Mb/s")
if mibBuilder.loadTexts:
    rprFairnessMaxAllowed.setReference("IEEE 802.17 Subclause 10.2.2, maxAllowedRate")
if mibBuilder.loadTexts:
    rprFairnessMaxAllowed.setDescription("The maximum value that the station is allowed to transmit local excess traffic to the ringlet. The default value is the physical ring rate.")


class _RprFairnessAgeCoef_Type(Unsigned32):
    """Custom type rprFairnessAgeCoef based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4),
    )


_RprFairnessAgeCoef_Type.__name__ = "Unsigned32"
_RprFairnessAgeCoef_Object = MibTableColumn
rprFairnessAgeCoef = _RprFairnessAgeCoef_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 6),
    _RprFairnessAgeCoef_Type()
)
rprFairnessAgeCoef.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessAgeCoef.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessAgeCoef.setReference("IEEE 802.17 Subclause 10.2.2, ageCoef")
if mibBuilder.loadTexts:
    rprFairnessAgeCoef.setDescription("The coefficient used by the aging procedure to specify the relative weights assigned to (a) the change in the value of a rate-counter during the most recent agingInterval and (b) the value of the rate-counter at the end of the previous agingInterval. The value is interpreted as 2 raised to the power specified by this attribute. The default value is 2, giving an aging coefficient of 2**2, or 4.")


class _RprFairnessRampCoef_Type(Unsigned32):
    """Custom type rprFairnessRampCoef based on Unsigned32"""
    defaultValue = 6

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 9),
    )


_RprFairnessRampCoef_Type.__name__ = "Unsigned32"
_RprFairnessRampCoef_Object = MibTableColumn
rprFairnessRampCoef = _RprFairnessRampCoef_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 7),
    _RprFairnessRampCoef_Type()
)
rprFairnessRampCoef.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessRampCoef.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessRampCoef.setReference("IEEE 802.17 Subclause 10.2.2, rampUpCoef")
if mibBuilder.loadTexts:
    rprFairnessRampCoef.setDescription("The coefficient used for ramping a rate. The value is interpreted as 2 raised to the power specified by this attribute. The default value is 6, giving a low-pass coefficient of 2**6, or 64.")


class _RprFairnessLpCoef_Type(Unsigned32):
    """Custom type rprFairnessLpCoef based on Unsigned32"""
    defaultValue = 6

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 9),
    )


_RprFairnessLpCoef_Type.__name__ = "Unsigned32"
_RprFairnessLpCoef_Object = MibTableColumn
rprFairnessLpCoef = _RprFairnessLpCoef_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 8),
    _RprFairnessLpCoef_Type()
)
rprFairnessLpCoef.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessLpCoef.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessLpCoef.setReference("IEEE 802.17 Subclause 10.2.2, lpCoef")
if mibBuilder.loadTexts:
    rprFairnessLpCoef.setDescription("The coefficient used by the low-pass filter procedure to specify the relative weights applied to (a) the increase in the rate-count value during the most recent agingInterval and (b) the previous low-pass filtered rate. The former is assigned a weight of 1 and the latter a weight of (lpCoef-1). The value is interpreted as 2 raised to the power specified by this attribute. The default value is 6, giving a low-pass coefficient of 2**6, or 64.")


class _RprFairnessAdvertisementRatio_Type(Unsigned32):
    """Custom type rprFairnessAdvertisementRatio based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 40),
    )


_RprFairnessAdvertisementRatio_Type.__name__ = "Unsigned32"
_RprFairnessAdvertisementRatio_Object = MibTableColumn
rprFairnessAdvertisementRatio = _RprFairnessAdvertisementRatio_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 9),
    _RprFairnessAdvertisementRatio_Type()
)
rprFairnessAdvertisementRatio.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessAdvertisementRatio.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessAdvertisementRatio.setUnits("0.00025")
if mibBuilder.loadTexts:
    rprFairnessAdvertisementRatio.setReference("IEEE 802.17 Subclause 10.2.2, advertisementRatio")
if mibBuilder.loadTexts:
    rprFairnessAdvertisementRatio.setDescription("The ratio between the link capacity reserved for fairness control messages and the total link capacity. Default value of fairness advertisement ratio is 5 units of 0.00025, i.e 0.00125.")


class _RprFairnessMcffReportCoef_Type(Unsigned32):
    """Custom type rprFairnessMcffReportCoef based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(8, 512),
    )


_RprFairnessMcffReportCoef_Type.__name__ = "Unsigned32"
_RprFairnessMcffReportCoef_Object = MibTableColumn
rprFairnessMcffReportCoef = _RprFairnessMcffReportCoef_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 10),
    _RprFairnessMcffReportCoef_Type()
)
rprFairnessMcffReportCoef.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessMcffReportCoef.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessMcffReportCoef.setReference("IEEE 802.17 Subclause 10.2.2, reportCoef")
if mibBuilder.loadTexts:
    rprFairnessMcffReportCoef.setDescription("Indicates the number of SCFF advertisingIntervals that elapse between the sending of successive MCFFs, This value allows the interval between sending MCFFs to be established as MCFF_reportingInterval = rprFairnessMcffReportCoef * SCFF_avertisingInterval. The default value is 10.")


class _RprFairnessActiveWeightsCoef_Type(Unsigned32):
    """Custom type rprFairnessActiveWeightsCoef based on Unsigned32"""
    defaultValue = 64

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(8, 512),
    )


_RprFairnessActiveWeightsCoef_Type.__name__ = "Unsigned32"
_RprFairnessActiveWeightsCoef_Object = MibTableColumn
rprFairnessActiveWeightsCoef = _RprFairnessActiveWeightsCoef_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 11),
    _RprFairnessActiveWeightsCoef_Type()
)
rprFairnessActiveWeightsCoef.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessActiveWeightsCoef.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessActiveWeightsCoef.setReference("IEEE 802.17 Subclause 10.2.2, activeWeightsCoef")
if mibBuilder.loadTexts:
    rprFairnessActiveWeightsCoef.setDescription("Indicates the number of agingIntervals that elapse between successive computations of activeWeights. This value allows the interval between computations of activeWeights to be established as activeWeightsInterval = activeWeightsCoef * agingInterval. The default value is 64.")


class _RprFairnessSTQHighThreshold_Type(Unsigned32):
    """Custom type rprFairnessSTQHighThreshold based on Unsigned32"""
    defaultValue = 250

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_RprFairnessSTQHighThreshold_Type.__name__ = "Unsigned32"
_RprFairnessSTQHighThreshold_Object = MibTableColumn
rprFairnessSTQHighThreshold = _RprFairnessSTQHighThreshold_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 12),
    _RprFairnessSTQHighThreshold_Type()
)
rprFairnessSTQHighThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessSTQHighThreshold.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessSTQHighThreshold.setUnits("Tenth of percent")
if mibBuilder.loadTexts:
    rprFairnessSTQHighThreshold.setReference("IEEE 802.17 Subclause 10.2.2, stqHighThreshold")
if mibBuilder.loadTexts:
    rprFairnessSTQHighThreshold.setDescription("A level of STQ occupancy at or above which CSFE frames are no longer admitted. Defined only for a dual transit-queue implementation. This attribute specifies the high threshold location in percentage of the STQ size. The allowed range is [2*mtuSize, stqFullThreshold -mtuSize]. The default value is 0.25*stqFullThreshold.")


class _RprFairnessSTQMedThreshold_Type(Unsigned32):
    """Custom type rprFairnessSTQMedThreshold based on Unsigned32"""
    defaultValue = 187

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_RprFairnessSTQMedThreshold_Type.__name__ = "Unsigned32"
_RprFairnessSTQMedThreshold_Object = MibTableColumn
rprFairnessSTQMedThreshold = _RprFairnessSTQMedThreshold_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 13),
    _RprFairnessSTQMedThreshold_Type()
)
rprFairnessSTQMedThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessSTQMedThreshold.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessSTQMedThreshold.setUnits("Tenth of percent")
if mibBuilder.loadTexts:
    rprFairnessSTQMedThreshold.setReference("IEEE 802.17 Subclause 10.2.2, stqMedThreshold")
if mibBuilder.loadTexts:
    rprFairnessSTQMedThreshold.setDescription("A level of buffer occupancy in a dual-queue deployment, at or above which congestion on the outbound link is declared. This attribute specifies the medium threshold location in percentage of the STQ size. The allowed range is [stqLowThreshold + mtuSize, stqHighThreshold - mtuSize]. The default value is 0.5 * (stqHighThreshold + stqLowThreshold).")


class _RprFairnessSTQLowThreshold_Type(Unsigned32):
    """Custom type rprFairnessSTQLowThreshold based on Unsigned32"""
    defaultValue = 125

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_RprFairnessSTQLowThreshold_Type.__name__ = "Unsigned32"
_RprFairnessSTQLowThreshold_Object = MibTableColumn
rprFairnessSTQLowThreshold = _RprFairnessSTQLowThreshold_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 14),
    _RprFairnessSTQLowThreshold_Type()
)
rprFairnessSTQLowThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessSTQLowThreshold.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessSTQLowThreshold.setUnits("Tenth of percent")
if mibBuilder.loadTexts:
    rprFairnessSTQLowThreshold.setReference("IEEE 802.17 Subclause 10.2.2, stqLowThreshold")
if mibBuilder.loadTexts:
    rprFairnessSTQLowThreshold.setDescription("A level of STQ occupancy at or above which congestion on the outbound link is imminent. Defined only for dual transit-queue implementations. This attribute specifies the low threshold location in percentage of the STQ size. The range is [mtuSize, stqHighThreshold -mtuSize]. The default value is 0.5*stqHighThreshold.")


class _RprFairnessRateHighThreshold_Type(Unsigned32):
    """Custom type rprFairnessRateHighThreshold based on Unsigned32"""
    defaultValue = 950

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(400, 990),
    )


_RprFairnessRateHighThreshold_Type.__name__ = "Unsigned32"
_RprFairnessRateHighThreshold_Object = MibTableColumn
rprFairnessRateHighThreshold = _RprFairnessRateHighThreshold_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 15),
    _RprFairnessRateHighThreshold_Type()
)
rprFairnessRateHighThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessRateHighThreshold.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessRateHighThreshold.setUnits("Tenth of percent")
if mibBuilder.loadTexts:
    rprFairnessRateHighThreshold.setReference("IEEE 802.17 Subclause 10.2.2, rateHighThreshold")
if mibBuilder.loadTexts:
    rprFairnessRateHighThreshold.setDescription("Rate at or above which congestion on the outbound link is declared. The range is [0.4 * unreservedRate, 0.99 * unreservedRate]. The default value is 0.95 * unreservedRate.")


class _RprFairnessRateLowThreshold_Type(Unsigned32):
    """Custom type rprFairnessRateLowThreshold based on Unsigned32"""
    defaultValue = 900

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(500, 990),
    )


_RprFairnessRateLowThreshold_Type.__name__ = "Unsigned32"
_RprFairnessRateLowThreshold_Object = MibTableColumn
rprFairnessRateLowThreshold = _RprFairnessRateLowThreshold_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 16),
    _RprFairnessRateLowThreshold_Type()
)
rprFairnessRateLowThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessRateLowThreshold.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessRateLowThreshold.setUnits("Tenth of percent")
if mibBuilder.loadTexts:
    rprFairnessRateLowThreshold.setReference("IEEE 802.17 Subclause 10.2.2, rateLowThreshold")
if mibBuilder.loadTexts:
    rprFairnessRateLowThreshold.setDescription("Rate at or above which congestion on the outbound link is imminent. The range is [0.5 * rateHighThreshold, 0.99 * rateHighThreshold]. The default value is 0.9 * rateHighThreshold")


class _RprFairnessResetWaterMarks_Type(Integer32):
    """Custom type rprFairnessResetWaterMarks based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("resetWaterMarks", 2))
    )


_RprFairnessResetWaterMarks_Type.__name__ = "Integer32"
_RprFairnessResetWaterMarks_Object = MibTableColumn
rprFairnessResetWaterMarks = _RprFairnessResetWaterMarks_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 17),
    _RprFairnessResetWaterMarks_Type()
)
rprFairnessResetWaterMarks.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprFairnessResetWaterMarks.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessResetWaterMarks.setDescription("Write resetWaterMarks to this attribute to reset the STQ water marks to the current occupancy. Default value is idle")


class _RprFairnessSTQHighWaterMark_Type(Unsigned32):
    """Custom type rprFairnessSTQHighWaterMark based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_RprFairnessSTQHighWaterMark_Type.__name__ = "Unsigned32"
_RprFairnessSTQHighWaterMark_Object = MibTableColumn
rprFairnessSTQHighWaterMark = _RprFairnessSTQHighWaterMark_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 18),
    _RprFairnessSTQHighWaterMark_Type()
)
rprFairnessSTQHighWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprFairnessSTQHighWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessSTQHighWaterMark.setUnits("Tenth of percent")
if mibBuilder.loadTexts:
    rprFairnessSTQHighWaterMark.setReference("IEEE 802.17 Subclause 10.2.2, stqHighWatermark")
if mibBuilder.loadTexts:
    rprFairnessSTQHighWaterMark.setDescription("The highest level of STQ occupancy since the last reset of this value, in percentage of the STQ size.")


class _RprFairnessSTQLowWaterMark_Type(Unsigned32):
    """Custom type rprFairnessSTQLowWaterMark based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_RprFairnessSTQLowWaterMark_Type.__name__ = "Unsigned32"
_RprFairnessSTQLowWaterMark_Object = MibTableColumn
rprFairnessSTQLowWaterMark = _RprFairnessSTQLowWaterMark_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 19),
    _RprFairnessSTQLowWaterMark_Type()
)
rprFairnessSTQLowWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprFairnessSTQLowWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessSTQLowWaterMark.setUnits("Tenth of percent")
if mibBuilder.loadTexts:
    rprFairnessSTQLowWaterMark.setReference("IEEE 802.17 Subclause 10.2.2, stqLowWatermark")
if mibBuilder.loadTexts:
    rprFairnessSTQLowWaterMark.setDescription("The lowest level of STQ occupancy since the last reset of this value, in percentage of the STQ size.")
_RprFairnessLastChange_Type = TimeStamp
_RprFairnessLastChange_Object = MibTableColumn
rprFairnessLastChange = _RprFairnessLastChange_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 20),
    _RprFairnessLastChange_Type()
)
rprFairnessLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprFairnessLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessLastChange.setDescription("The value of sysUpTime at the time when any of the following attributes changes: rprFairnessRingletWeight, rprFairnessReservedRate, rprFairnessMaxAllowed, rprFairnessAgeCoef, rprFairnessRampCoef, rprFairnessLpCoef, rprFairnessAdvertisementRatio, rprFairnessSTQHighThreshold, rprFairnessSTQLowThreshold rprFairnessResetWaterMarks.")
_RprFairnessChanges_Type = Counter32
_RprFairnessChanges_Object = MibTableColumn
rprFairnessChanges = _RprFairnessChanges_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 2, 1, 21),
    _RprFairnessChanges_Type()
)
rprFairnessChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprFairnessChanges.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessChanges.setDescription("Indicates number of times rprFairnessLastChange changed. The discontinued counter value is indicated by the ifCounterDiscontinuityTime value.")
_RprOamTable_Object = MibTable
rprOamTable = _RprOamTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3)
)
if mibBuilder.loadTexts:
    rprOamTable.setStatus("current")
if mibBuilder.loadTexts:
    rprOamTable.setDescription("A table of RPR OAM actions. The table is designed to support a one action at a time on an RPR interface. All read-write attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprOamEntry_Object = MibTableRow
rprOamEntry = _RprOamEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1)
)
rprOamEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprOamIfIndex"),
)
if mibBuilder.loadTexts:
    rprOamEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprOamEntry.setDescription("OAM Echo and Flush control for an RPR interface")
_RprOamIfIndex_Type = InterfaceIndex
_RprOamIfIndex_Object = MibTableColumn
rprOamIfIndex = _RprOamIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 1),
    _RprOamIfIndex_Type()
)
rprOamIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprOamIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprOamIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprOamIfIndex.setDescription("The ifIndex of this RPR interface.")


class _RprOamActionType_Type(Integer32):
    """Custom type rprOamActionType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("echo", 1),
          ("flush", 2))
    )


_RprOamActionType_Type.__name__ = "Integer32"
_RprOamActionType_Object = MibTableColumn
rprOamActionType = _RprOamActionType_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 2),
    _RprOamActionType_Type()
)
rprOamActionType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamActionType.setStatus("current")
if mibBuilder.loadTexts:
    rprOamActionType.setReference("IEEE 802.17 Subclause 12.4.1, OAM_ECHO_REQ, and 12.4.3, OAM_FLUSH_REQ")
if mibBuilder.loadTexts:
    rprOamActionType.setDescription("The type of OAM action. The valid values for this object are: (1) echo (2) flush.")
_RprOamDestAddress_Type = MacAddress
_RprOamDestAddress_Object = MibTableColumn
rprOamDestAddress = _RprOamDestAddress_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 3),
    _RprOamDestAddress_Type()
)
rprOamDestAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamDestAddress.setStatus("current")
if mibBuilder.loadTexts:
    rprOamDestAddress.setReference("IEEE 802.17 Subclause 12.4.1 and 12.4.3, destination_address")
if mibBuilder.loadTexts:
    rprOamDestAddress.setDescription("The 48-bit MAC address of the destination station of OAM session.")


class _RprOamRequestRinglet_Type(RprOamRinglet):
    """Custom type rprOamRequestRinglet based on RprOamRinglet"""
    defaultValue = 1


_RprOamRequestRinglet_Type.__name__ = "RprOamRinglet"
_RprOamRequestRinglet_Object = MibTableColumn
rprOamRequestRinglet = _RprOamRequestRinglet_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 4),
    _RprOamRequestRinglet_Type()
)
rprOamRequestRinglet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamRequestRinglet.setStatus("current")
if mibBuilder.loadTexts:
    rprOamRequestRinglet.setReference("IEEE 802.17 Subclause 12.4.1 and 12.4.3, ringlet_id")
if mibBuilder.loadTexts:
    rprOamRequestRinglet.setDescription("The ringlet ID on which the OAM request should be sent.")


class _RprOamResponseRinglet_Type(RprOamRinglet):
    """Custom type rprOamResponseRinglet based on RprOamRinglet"""
    defaultValue = 1


_RprOamResponseRinglet_Type.__name__ = "RprOamRinglet"
_RprOamResponseRinglet_Object = MibTableColumn
rprOamResponseRinglet = _RprOamResponseRinglet_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 5),
    _RprOamResponseRinglet_Type()
)
rprOamResponseRinglet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamResponseRinglet.setStatus("current")
if mibBuilder.loadTexts:
    rprOamResponseRinglet.setReference("IEEE 802.17 Subclause 12.4.1, response_ringlet")
if mibBuilder.loadTexts:
    rprOamResponseRinglet.setDescription("The ringlet ID on which the OAM response should be replied.")


class _RprOamClassOfService_Type(Integer32):
    """Custom type rprOamClassOfService based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("classA", 1),
          ("classB", 2),
          ("classC", 3))
    )


_RprOamClassOfService_Type.__name__ = "Integer32"
_RprOamClassOfService_Object = MibTableColumn
rprOamClassOfService = _RprOamClassOfService_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 6),
    _RprOamClassOfService_Type()
)
rprOamClassOfService.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamClassOfService.setStatus("current")
if mibBuilder.loadTexts:
    rprOamClassOfService.setReference("IEEE 802.17 Subclause 12.4.1 and 12.4.3, service_class")
if mibBuilder.loadTexts:
    rprOamClassOfService.setDescription("The class-of-service of OAM session frames")


class _RprOamUserData_Type(OctetString):
    """Custom type rprOamUserData based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 1024),
    )


_RprOamUserData_Type.__name__ = "OctetString"
_RprOamUserData_Object = MibTableColumn
rprOamUserData = _RprOamUserData_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 7),
    _RprOamUserData_Type()
)
rprOamUserData.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamUserData.setStatus("current")
if mibBuilder.loadTexts:
    rprOamUserData.setReference("IEEE 802.17 Subclause 12.4.1 and 12.4.3, user_data")
if mibBuilder.loadTexts:
    rprOamUserData.setDescription("The operator assigned user specific data.")


class _RprOamProtected_Type(TruthValue):
    """Custom type rprOamProtected based on TruthValue"""
    defaultValue = 2


_RprOamProtected_Type.__name__ = "TruthValue"
_RprOamProtected_Object = MibTableColumn
rprOamProtected = _RprOamProtected_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 8),
    _RprOamProtected_Type()
)
rprOamProtected.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamProtected.setStatus("current")
if mibBuilder.loadTexts:
    rprOamProtected.setReference("IEEE 802.17 Subclause 12.4.1 and 12.4.3, mac_protection")
if mibBuilder.loadTexts:
    rprOamProtected.setDescription("Indicates whether the OAM action should be protected. In a wrapping ring, If true, the WE (wrap eligible) bit of the OAM action frame is set to 1. Otherwise, the WE bit is set to 0. In steering ring, If true, in case of failure on the requested ringlet between the source and the destination stations, the OAM action frame will be steered to the alternative ringlet. Otherwise, the OAM action frame will be sent through the requested ringlet regardless of its protection state.")


class _RprOamRequestCount_Type(Unsigned32):
    """Custom type rprOamRequestCount based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RprOamRequestCount_Type.__name__ = "Unsigned32"
_RprOamRequestCount_Object = MibTableColumn
rprOamRequestCount = _RprOamRequestCount_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 9),
    _RprOamRequestCount_Type()
)
rprOamRequestCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamRequestCount.setStatus("current")
if mibBuilder.loadTexts:
    rprOamRequestCount.setDescription("Indicates the number of OAM requests to send. Default value of OAM request action is 1.")


class _RprOamTimeout_Type(Unsigned32):
    """Custom type rprOamTimeout based on Unsigned32"""
    defaultValue = 500

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_RprOamTimeout_Type.__name__ = "Unsigned32"
_RprOamTimeout_Object = MibTableColumn
rprOamTimeout = _RprOamTimeout_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 10),
    _RprOamTimeout_Type()
)
rprOamTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamTimeout.setStatus("current")
if mibBuilder.loadTexts:
    rprOamTimeout.setUnits("10usec")
if mibBuilder.loadTexts:
    rprOamTimeout.setDescription("Indicates the timer to declare OAM action timeout, in 10usec units. Default value of OAM timeout is 500 units of 10usec (i.e. 5 ms)")


class _RprOamControl_Type(Integer32):
    """Custom type rprOamControl based on Integer32"""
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
        *(("idle", 1),
          ("active", 2),
          ("abort", 3))
    )


_RprOamControl_Type.__name__ = "Integer32"
_RprOamControl_Object = MibTableColumn
rprOamControl = _RprOamControl_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 11),
    _RprOamControl_Type()
)
rprOamControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rprOamControl.setStatus("current")
if mibBuilder.loadTexts:
    rprOamControl.setDescription("Control of an OAM action. The valid values for this object are: (1) idle (2) active (3) abort. Default value of OAM control is idle.")


class _RprOamResponseCount_Type(Unsigned32):
    """Custom type rprOamResponseCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RprOamResponseCount_Type.__name__ = "Unsigned32"
_RprOamResponseCount_Object = MibTableColumn
rprOamResponseCount = _RprOamResponseCount_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 12),
    _RprOamResponseCount_Type()
)
rprOamResponseCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprOamResponseCount.setStatus("current")
if mibBuilder.loadTexts:
    rprOamResponseCount.setDescription("Indicates the number of OAM actions responses received.")


class _RprOamAvResponseTime_Type(Unsigned32):
    """Custom type rprOamAvResponseTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RprOamAvResponseTime_Type.__name__ = "Unsigned32"
_RprOamAvResponseTime_Object = MibTableColumn
rprOamAvResponseTime = _RprOamAvResponseTime_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 13),
    _RprOamAvResponseTime_Type()
)
rprOamAvResponseTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprOamAvResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    rprOamAvResponseTime.setUnits("10usec")
if mibBuilder.loadTexts:
    rprOamAvResponseTime.setDescription("Average response time to receive the OAM reply.")


class _RprOamResponseStatus_Type(Integer32):
    """Custom type rprOamResponseStatus based on Integer32"""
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
          ("inProcess", 2),
          ("error", 3),
          ("success", 4))
    )


_RprOamResponseStatus_Type.__name__ = "Integer32"
_RprOamResponseStatus_Object = MibTableColumn
rprOamResponseStatus = _RprOamResponseStatus_Object(
    (1, 0, 8802, 17, 1, 1, 1, 2, 3, 1, 14),
    _RprOamResponseStatus_Type()
)
rprOamResponseStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprOamResponseStatus.setStatus("current")
if mibBuilder.loadTexts:
    rprOamResponseStatus.setDescription("Status of an OAM action. The valid values for this object are: (1) unknown (2) inProcess (3) error (4) success. The action status is success if at least 90% of the responses were received till timeout.")
_RprSpanCounters_ObjectIdentity = ObjectIdentity
rprSpanCounters = _RprSpanCounters_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 1, 3)
)
_RprSpanCountersCurrentTable_Object = MibTable
rprSpanCountersCurrentTable = _RprSpanCountersCurrentTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    rprSpanCountersCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCountersCurrentTable.setDescription("The RPR MAC Span interface current counters table. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprSpanCountersCurrentEntry_Object = MibTableRow
rprSpanCountersCurrentEntry = _RprSpanCountersCurrentEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1)
)
rprSpanCountersCurrentEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanCurrentIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanCurrentSpan"),
)
if mibBuilder.loadTexts:
    rprSpanCountersCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCountersCurrentEntry.setDescription("Frames and octets statistics for the current interval for the RPR MAC Span interface. The corresponding instance of rprIfStatsControlTimeElapsed indicates the number of seconds which have elapsed so far in the current interval.")
_RprSpanCurrentIfIndex_Type = InterfaceIndex
_RprSpanCurrentIfIndex_Object = MibTableColumn
rprSpanCurrentIfIndex = _RprSpanCurrentIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 1),
    _RprSpanCurrentIfIndex_Type()
)
rprSpanCurrentIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanCurrentIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprSpanCurrentIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanCurrentSpan_Type = RprSpan
_RprSpanCurrentSpan_Object = MibTableColumn
rprSpanCurrentSpan = _RprSpanCurrentSpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 2),
    _RprSpanCurrentSpan_Type()
)
rprSpanCurrentSpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanCurrentSpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentSpan.setDescription("An indication of the span of the interface for which this row contains information.")
_RprSpanCurrentInUcastClassAFrames_Type = HCPerfCurrentCount
_RprSpanCurrentInUcastClassAFrames_Object = MibTableColumn
rprSpanCurrentInUcastClassAFrames = _RprSpanCurrentInUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 3),
    _RprSpanCurrentInUcastClassAFrames_Type()
)
rprSpanCurrentInUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassAFrames.setDescription("The number of received (PHY to MAC) classA unicast frames in the current interval.")
_RprSpanCurrentInUcastClassAOctets_Type = HCPerfCurrentCount
_RprSpanCurrentInUcastClassAOctets_Object = MibTableColumn
rprSpanCurrentInUcastClassAOctets = _RprSpanCurrentInUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 4),
    _RprSpanCurrentInUcastClassAOctets_Type()
)
rprSpanCurrentInUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassAOctets.setDescription("The number of received (PHY to MAC) classA unicast octets, in the current interval.")
_RprSpanCurrentInUcastClassBCirFrames_Type = HCPerfCurrentCount
_RprSpanCurrentInUcastClassBCirFrames_Object = MibTableColumn
rprSpanCurrentInUcastClassBCirFrames = _RprSpanCurrentInUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 5),
    _RprSpanCurrentInUcastClassBCirFrames_Type()
)
rprSpanCurrentInUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassBCirFrames.setDescription("The number of received (PHY to MAC) classB CIR unicast frames in the current interval.")
_RprSpanCurrentInUcastClassBCirOctets_Type = HCPerfCurrentCount
_RprSpanCurrentInUcastClassBCirOctets_Object = MibTableColumn
rprSpanCurrentInUcastClassBCirOctets = _RprSpanCurrentInUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 6),
    _RprSpanCurrentInUcastClassBCirOctets_Type()
)
rprSpanCurrentInUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassBCirOctets.setDescription("The number of received (PHY to MAC) classB CIR unicast octets in the current interval.")
_RprSpanCurrentInUcastClassBEirFrames_Type = HCPerfCurrentCount
_RprSpanCurrentInUcastClassBEirFrames_Object = MibTableColumn
rprSpanCurrentInUcastClassBEirFrames = _RprSpanCurrentInUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 7),
    _RprSpanCurrentInUcastClassBEirFrames_Type()
)
rprSpanCurrentInUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassBEirFrames.setDescription("The number of received (PHY to MAC) classB EIR unicast frames in the current interval.")
_RprSpanCurrentInUcastClassBEirOctets_Type = HCPerfCurrentCount
_RprSpanCurrentInUcastClassBEirOctets_Object = MibTableColumn
rprSpanCurrentInUcastClassBEirOctets = _RprSpanCurrentInUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 8),
    _RprSpanCurrentInUcastClassBEirOctets_Type()
)
rprSpanCurrentInUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassBEirOctets.setDescription("The number of received (PHY to MAC) classB EIR unicast octets in the current interval.")
_RprSpanCurrentInUcastClassCFrames_Type = HCPerfCurrentCount
_RprSpanCurrentInUcastClassCFrames_Object = MibTableColumn
rprSpanCurrentInUcastClassCFrames = _RprSpanCurrentInUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 9),
    _RprSpanCurrentInUcastClassCFrames_Type()
)
rprSpanCurrentInUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassCFrames.setDescription("The number of received (PHY to MAC) classC unicast frames in the current interval.")
_RprSpanCurrentInUcastClassCOctets_Type = HCPerfCurrentCount
_RprSpanCurrentInUcastClassCOctets_Object = MibTableColumn
rprSpanCurrentInUcastClassCOctets = _RprSpanCurrentInUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 10),
    _RprSpanCurrentInUcastClassCOctets_Type()
)
rprSpanCurrentInUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInUcastClassCOctets.setDescription("The number of received (PHY to MAC) classC unicast octets in the current interval.")
_RprSpanCurrentInMcastClassAFrames_Type = HCPerfCurrentCount
_RprSpanCurrentInMcastClassAFrames_Object = MibTableColumn
rprSpanCurrentInMcastClassAFrames = _RprSpanCurrentInMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 11),
    _RprSpanCurrentInMcastClassAFrames_Type()
)
rprSpanCurrentInMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassAFrames.setDescription("The number of received (PHY to MAC) classA multicast and broadcast frames in the current interval.")
_RprSpanCurrentInMcastClassAOctets_Type = HCPerfCurrentCount
_RprSpanCurrentInMcastClassAOctets_Object = MibTableColumn
rprSpanCurrentInMcastClassAOctets = _RprSpanCurrentInMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 12),
    _RprSpanCurrentInMcastClassAOctets_Type()
)
rprSpanCurrentInMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassAOctets.setDescription("The number of received (PHY to MAC) classA multicast and broadcast octets in the current interval.")
_RprSpanCurrentInMcastClassBCirFrames_Type = HCPerfCurrentCount
_RprSpanCurrentInMcastClassBCirFrames_Object = MibTableColumn
rprSpanCurrentInMcastClassBCirFrames = _RprSpanCurrentInMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 13),
    _RprSpanCurrentInMcastClassBCirFrames_Type()
)
rprSpanCurrentInMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassBCirFrames.setDescription("The number of received (PHY to MAC) classB CIR multicast and broadcast frames in the current interval.")
_RprSpanCurrentInMcastClassBCirOctets_Type = HCPerfCurrentCount
_RprSpanCurrentInMcastClassBCirOctets_Object = MibTableColumn
rprSpanCurrentInMcastClassBCirOctets = _RprSpanCurrentInMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 14),
    _RprSpanCurrentInMcastClassBCirOctets_Type()
)
rprSpanCurrentInMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassBCirOctets.setDescription("The number of received (PHY to MAC) classB CIR multicast and broadcast octets in the current interval.")
_RprSpanCurrentInMcastClassBEirFrames_Type = HCPerfCurrentCount
_RprSpanCurrentInMcastClassBEirFrames_Object = MibTableColumn
rprSpanCurrentInMcastClassBEirFrames = _RprSpanCurrentInMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 15),
    _RprSpanCurrentInMcastClassBEirFrames_Type()
)
rprSpanCurrentInMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassBEirFrames.setDescription("The number of received (PHY to MAC) classB EIR multicast and broadcast frames in the current interval.")
_RprSpanCurrentInMcastClassBEirOctets_Type = HCPerfCurrentCount
_RprSpanCurrentInMcastClassBEirOctets_Object = MibTableColumn
rprSpanCurrentInMcastClassBEirOctets = _RprSpanCurrentInMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 16),
    _RprSpanCurrentInMcastClassBEirOctets_Type()
)
rprSpanCurrentInMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassBEirOctets.setDescription("The number of received (PHY to MAC) classB EIR multicast and broadcast octets in the current interval.")
_RprSpanCurrentInMcastClassCFrames_Type = HCPerfCurrentCount
_RprSpanCurrentInMcastClassCFrames_Object = MibTableColumn
rprSpanCurrentInMcastClassCFrames = _RprSpanCurrentInMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 17),
    _RprSpanCurrentInMcastClassCFrames_Type()
)
rprSpanCurrentInMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassCFrames.setDescription("The number of received (PHY to MAC) classC multicast and broadcast frames in the current interval.")
_RprSpanCurrentInMcastClassCOctets_Type = HCPerfCurrentCount
_RprSpanCurrentInMcastClassCOctets_Object = MibTableColumn
rprSpanCurrentInMcastClassCOctets = _RprSpanCurrentInMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 18),
    _RprSpanCurrentInMcastClassCOctets_Type()
)
rprSpanCurrentInMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentInMcastClassCOctets.setDescription("The number of received (PHY to MAC) classC multicast and broadcast octets in the current interval.")
_RprSpanCurrentOutUcastClassAFrames_Type = HCPerfCurrentCount
_RprSpanCurrentOutUcastClassAFrames_Object = MibTableColumn
rprSpanCurrentOutUcastClassAFrames = _RprSpanCurrentOutUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 19),
    _RprSpanCurrentOutUcastClassAFrames_Type()
)
rprSpanCurrentOutUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassAFrames.setDescription("The number of transmitted (MAC to PHY) classA unicast frames in the current interval.")
_RprSpanCurrentOutUcastClassAOctets_Type = HCPerfCurrentCount
_RprSpanCurrentOutUcastClassAOctets_Object = MibTableColumn
rprSpanCurrentOutUcastClassAOctets = _RprSpanCurrentOutUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 20),
    _RprSpanCurrentOutUcastClassAOctets_Type()
)
rprSpanCurrentOutUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassAOctets.setDescription("The number of transmitted (MAC to PHY) classA unicast octets in the current interval.")
_RprSpanCurrentOutUcastClassBCirFrames_Type = HCPerfCurrentCount
_RprSpanCurrentOutUcastClassBCirFrames_Object = MibTableColumn
rprSpanCurrentOutUcastClassBCirFrames = _RprSpanCurrentOutUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 21),
    _RprSpanCurrentOutUcastClassBCirFrames_Type()
)
rprSpanCurrentOutUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassBCirFrames.setDescription("The number of transmitted (MAC to PHY) classB CIR unicast frames in the current interval.")
_RprSpanCurrentOutUcastClassBCirOctets_Type = HCPerfCurrentCount
_RprSpanCurrentOutUcastClassBCirOctets_Object = MibTableColumn
rprSpanCurrentOutUcastClassBCirOctets = _RprSpanCurrentOutUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 22),
    _RprSpanCurrentOutUcastClassBCirOctets_Type()
)
rprSpanCurrentOutUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassBCirOctets.setDescription("The number of transmitted (MAC to PHY) classB CIR unicast octets in the current interval.")
_RprSpanCurrentOutUcastClassBEirFrames_Type = HCPerfCurrentCount
_RprSpanCurrentOutUcastClassBEirFrames_Object = MibTableColumn
rprSpanCurrentOutUcastClassBEirFrames = _RprSpanCurrentOutUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 23),
    _RprSpanCurrentOutUcastClassBEirFrames_Type()
)
rprSpanCurrentOutUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassBEirFrames.setDescription("The number of transmitted (MAC to PHY) classB EIR unicast frames in the current interval.")
_RprSpanCurrentOutUcastClassBEirOctets_Type = HCPerfCurrentCount
_RprSpanCurrentOutUcastClassBEirOctets_Object = MibTableColumn
rprSpanCurrentOutUcastClassBEirOctets = _RprSpanCurrentOutUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 24),
    _RprSpanCurrentOutUcastClassBEirOctets_Type()
)
rprSpanCurrentOutUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassBEirOctets.setDescription("The number of transmitted (MAC to PHY) classB EIR unicast octets in the current interval.")
_RprSpanCurrentOutUcastClassCFrames_Type = HCPerfCurrentCount
_RprSpanCurrentOutUcastClassCFrames_Object = MibTableColumn
rprSpanCurrentOutUcastClassCFrames = _RprSpanCurrentOutUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 25),
    _RprSpanCurrentOutUcastClassCFrames_Type()
)
rprSpanCurrentOutUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassCFrames.setDescription("The number of transmitted (MAC to PHY) classC unicast frames in the current interval.")
_RprSpanCurrentOutUcastClassCOctets_Type = HCPerfCurrentCount
_RprSpanCurrentOutUcastClassCOctets_Object = MibTableColumn
rprSpanCurrentOutUcastClassCOctets = _RprSpanCurrentOutUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 26),
    _RprSpanCurrentOutUcastClassCOctets_Type()
)
rprSpanCurrentOutUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutUcastClassCOctets.setDescription("The number of transmitted (MAC to PHY) classC unicast octets in the current interval.")
_RprSpanCurrentOutMcastClassAFrames_Type = HCPerfCurrentCount
_RprSpanCurrentOutMcastClassAFrames_Object = MibTableColumn
rprSpanCurrentOutMcastClassAFrames = _RprSpanCurrentOutMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 27),
    _RprSpanCurrentOutMcastClassAFrames_Type()
)
rprSpanCurrentOutMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassAFrames.setDescription("The number of transmitted (MAC to PHY) classA multicast and broadcast frames in the current interval.")
_RprSpanCurrentOutMcastClassAOctets_Type = HCPerfCurrentCount
_RprSpanCurrentOutMcastClassAOctets_Object = MibTableColumn
rprSpanCurrentOutMcastClassAOctets = _RprSpanCurrentOutMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 28),
    _RprSpanCurrentOutMcastClassAOctets_Type()
)
rprSpanCurrentOutMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassAOctets.setDescription("The number of transmitted (MAC to PHY) classA multicast and broadcast octets in the current interval.")
_RprSpanCurrentOutMcastClassBCirFrames_Type = HCPerfCurrentCount
_RprSpanCurrentOutMcastClassBCirFrames_Object = MibTableColumn
rprSpanCurrentOutMcastClassBCirFrames = _RprSpanCurrentOutMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 29),
    _RprSpanCurrentOutMcastClassBCirFrames_Type()
)
rprSpanCurrentOutMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassBCirFrames.setDescription("The number of transmitted (MAC to PHY) classB CIR multicast and broadcast frames in the current interval.")
_RprSpanCurrentOutMcastClassBCirOctets_Type = HCPerfCurrentCount
_RprSpanCurrentOutMcastClassBCirOctets_Object = MibTableColumn
rprSpanCurrentOutMcastClassBCirOctets = _RprSpanCurrentOutMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 30),
    _RprSpanCurrentOutMcastClassBCirOctets_Type()
)
rprSpanCurrentOutMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassBCirOctets.setDescription("The number of transmitted (MAC to PHY) classB CIR multicast and broadcast octets in the current interval.")
_RprSpanCurrentOutMcastClassBEirFrames_Type = HCPerfCurrentCount
_RprSpanCurrentOutMcastClassBEirFrames_Object = MibTableColumn
rprSpanCurrentOutMcastClassBEirFrames = _RprSpanCurrentOutMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 31),
    _RprSpanCurrentOutMcastClassBEirFrames_Type()
)
rprSpanCurrentOutMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassBEirFrames.setDescription("The number of transmitted (MAC to PHY) classB EIR multicast and broadcast frames in the current interval.")
_RprSpanCurrentOutMcastClassBEirOctets_Type = HCPerfCurrentCount
_RprSpanCurrentOutMcastClassBEirOctets_Object = MibTableColumn
rprSpanCurrentOutMcastClassBEirOctets = _RprSpanCurrentOutMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 32),
    _RprSpanCurrentOutMcastClassBEirOctets_Type()
)
rprSpanCurrentOutMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassBEirOctets.setDescription("The number of transmitted (MAC to PHY) classB EIR multicast and broadcast octets in the current interval.")
_RprSpanCurrentOutMcastClassCFrames_Type = HCPerfCurrentCount
_RprSpanCurrentOutMcastClassCFrames_Object = MibTableColumn
rprSpanCurrentOutMcastClassCFrames = _RprSpanCurrentOutMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 33),
    _RprSpanCurrentOutMcastClassCFrames_Type()
)
rprSpanCurrentOutMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassCFrames.setDescription("The number of transmitted (MAC to PHY) classC multicast and broadcast frames in the current interval.")
_RprSpanCurrentOutMcastClassCOctets_Type = HCPerfCurrentCount
_RprSpanCurrentOutMcastClassCOctets_Object = MibTableColumn
rprSpanCurrentOutMcastClassCOctets = _RprSpanCurrentOutMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 1, 1, 34),
    _RprSpanCurrentOutMcastClassCOctets_Type()
)
rprSpanCurrentOutMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentOutMcastClassCOctets.setDescription("The number of transmitted (MAC to PHY) classC multicast and broadcast octets in the current interval.")
_RprSpanCountersIntervalTable_Object = MibTable
rprSpanCountersIntervalTable = _RprSpanCountersIntervalTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2)
)
if mibBuilder.loadTexts:
    rprSpanCountersIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCountersIntervalTable.setDescription("The RPR MAC Span interface interval counters table. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprSpanCountersIntervalEntry_Object = MibTableRow
rprSpanCountersIntervalEntry = _RprSpanCountersIntervalEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1)
)
rprSpanCountersIntervalEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanIntervalIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanIntervalSpan"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanIntervalNumber"),
)
if mibBuilder.loadTexts:
    rprSpanCountersIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCountersIntervalEntry.setDescription("Frames and octets statistics collected for a particular interval for the RPR MAC Span interface of a particular span of a particular RPR interface. The corresponding instance of rprIfValidIntervals indicates the number of intervals for which the set of statistics is available.")
_RprSpanIntervalIfIndex_Type = InterfaceIndex
_RprSpanIntervalIfIndex_Object = MibTableColumn
rprSpanIntervalIfIndex = _RprSpanIntervalIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 1),
    _RprSpanIntervalIfIndex_Type()
)
rprSpanIntervalIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanIntervalIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanIntervalSpan_Type = RprSpan
_RprSpanIntervalSpan_Object = MibTableColumn
rprSpanIntervalSpan = _RprSpanIntervalSpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 2),
    _RprSpanIntervalSpan_Type()
)
rprSpanIntervalSpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanIntervalSpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalSpan.setDescription("An indication of the span of the interface for which this row contains information.")


class _RprSpanIntervalNumber_Type(Unsigned32):
    """Custom type rprSpanIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_RprSpanIntervalNumber_Type.__name__ = "Unsigned32"
_RprSpanIntervalNumber_Object = MibTableColumn
rprSpanIntervalNumber = _RprSpanIntervalNumber_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 3),
    _RprSpanIntervalNumber_Type()
)
rprSpanIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalNumber.setDescription("A number between 1 and 96, which identifies the intervals for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and interval identified by N is the interval immediately preceding the one identified by N-1.")
_RprSpanIntervalValidData_Type = TruthValue
_RprSpanIntervalValidData_Object = MibTableColumn
rprSpanIntervalValidData = _RprSpanIntervalValidData_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 4),
    _RprSpanIntervalValidData_Type()
)
rprSpanIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalValidData.setDescription("This variable indicates if the data for this interval is valid. It will be valid if it contains data for 900 seconds plus or minus 10 seconds.")


class _RprSpanIntervalTimeElapsed_Type(Unsigned32):
    """Custom type rprSpanIntervalTimeElapsed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_RprSpanIntervalTimeElapsed_Type.__name__ = "Unsigned32"
_RprSpanIntervalTimeElapsed_Object = MibTableColumn
rprSpanIntervalTimeElapsed = _RprSpanIntervalTimeElapsed_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 5),
    _RprSpanIntervalTimeElapsed_Type()
)
rprSpanIntervalTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalTimeElapsed.setUnits("Seconds")
if mibBuilder.loadTexts:
    rprSpanIntervalTimeElapsed.setDescription("The duration of a particular interval in seconds. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")
_RprSpanIntervalStartTime_Type = DateAndTime
_RprSpanIntervalStartTime_Object = MibTableColumn
rprSpanIntervalStartTime = _RprSpanIntervalStartTime_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 6),
    _RprSpanIntervalStartTime_Type()
)
rprSpanIntervalStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalStartTime.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalStartTime.setDescription("Indicates the wall clock time that this interval started.")
_RprSpanIntervalInUcastClassAFrames_Type = HCPerfIntervalCount
_RprSpanIntervalInUcastClassAFrames_Object = MibTableColumn
rprSpanIntervalInUcastClassAFrames = _RprSpanIntervalInUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 7),
    _RprSpanIntervalInUcastClassAFrames_Type()
)
rprSpanIntervalInUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassAFrames.setDescription("The number of received (PHY to MAC) classA unicast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalInUcastClassAOctets_Type = HCPerfIntervalCount
_RprSpanIntervalInUcastClassAOctets_Object = MibTableColumn
rprSpanIntervalInUcastClassAOctets = _RprSpanIntervalInUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 8),
    _RprSpanIntervalInUcastClassAOctets_Type()
)
rprSpanIntervalInUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassAOctets.setDescription("The number of received (PHY to MAC) classA unicast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalInUcastClassBCirFrames_Type = HCPerfIntervalCount
_RprSpanIntervalInUcastClassBCirFrames_Object = MibTableColumn
rprSpanIntervalInUcastClassBCirFrames = _RprSpanIntervalInUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 9),
    _RprSpanIntervalInUcastClassBCirFrames_Type()
)
rprSpanIntervalInUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassBCirFrames.setDescription("The number of received (PHY to MAC) classB CIR unicast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalInUcastClassBCirOctets_Type = HCPerfIntervalCount
_RprSpanIntervalInUcastClassBCirOctets_Object = MibTableColumn
rprSpanIntervalInUcastClassBCirOctets = _RprSpanIntervalInUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 10),
    _RprSpanIntervalInUcastClassBCirOctets_Type()
)
rprSpanIntervalInUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassBCirOctets.setDescription("The number of received (PHY to MAC) classB CIR unicast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalInUcastClassBEirFrames_Type = HCPerfIntervalCount
_RprSpanIntervalInUcastClassBEirFrames_Object = MibTableColumn
rprSpanIntervalInUcastClassBEirFrames = _RprSpanIntervalInUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 11),
    _RprSpanIntervalInUcastClassBEirFrames_Type()
)
rprSpanIntervalInUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassBEirFrames.setDescription("The number of received (PHY to MAC) classB EIR unicast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalInUcastClassBEirOctets_Type = HCPerfIntervalCount
_RprSpanIntervalInUcastClassBEirOctets_Object = MibTableColumn
rprSpanIntervalInUcastClassBEirOctets = _RprSpanIntervalInUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 12),
    _RprSpanIntervalInUcastClassBEirOctets_Type()
)
rprSpanIntervalInUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassBEirOctets.setDescription("The number of received (PHY to MAC) classB EIR unicast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalInUcastClassCFrames_Type = HCPerfIntervalCount
_RprSpanIntervalInUcastClassCFrames_Object = MibTableColumn
rprSpanIntervalInUcastClassCFrames = _RprSpanIntervalInUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 13),
    _RprSpanIntervalInUcastClassCFrames_Type()
)
rprSpanIntervalInUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassCFrames.setDescription("The number of received (PHY to MAC) classC unicast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalInUcastClassCOctets_Type = HCPerfIntervalCount
_RprSpanIntervalInUcastClassCOctets_Object = MibTableColumn
rprSpanIntervalInUcastClassCOctets = _RprSpanIntervalInUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 14),
    _RprSpanIntervalInUcastClassCOctets_Type()
)
rprSpanIntervalInUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInUcastClassCOctets.setDescription("The number of received (PHY to MAC) classC unicast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalInMcastClassAFrames_Type = HCPerfIntervalCount
_RprSpanIntervalInMcastClassAFrames_Object = MibTableColumn
rprSpanIntervalInMcastClassAFrames = _RprSpanIntervalInMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 15),
    _RprSpanIntervalInMcastClassAFrames_Type()
)
rprSpanIntervalInMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassAFrames.setDescription("The number of received (PHY to MAC) classA multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalInMcastClassAOctets_Type = HCPerfIntervalCount
_RprSpanIntervalInMcastClassAOctets_Object = MibTableColumn
rprSpanIntervalInMcastClassAOctets = _RprSpanIntervalInMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 16),
    _RprSpanIntervalInMcastClassAOctets_Type()
)
rprSpanIntervalInMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassAOctets.setDescription("The number of received (PHY to MAC) classA multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalInMcastClassBCirFrames_Type = HCPerfIntervalCount
_RprSpanIntervalInMcastClassBCirFrames_Object = MibTableColumn
rprSpanIntervalInMcastClassBCirFrames = _RprSpanIntervalInMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 17),
    _RprSpanIntervalInMcastClassBCirFrames_Type()
)
rprSpanIntervalInMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassBCirFrames.setDescription("The number of received (PHY to MAC) classB CIR multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalInMcastClassBCirOctets_Type = HCPerfIntervalCount
_RprSpanIntervalInMcastClassBCirOctets_Object = MibTableColumn
rprSpanIntervalInMcastClassBCirOctets = _RprSpanIntervalInMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 18),
    _RprSpanIntervalInMcastClassBCirOctets_Type()
)
rprSpanIntervalInMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassBCirOctets.setDescription("The number of received (PHY to MAC) classB CIR multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalInMcastClassBEirFrames_Type = HCPerfIntervalCount
_RprSpanIntervalInMcastClassBEirFrames_Object = MibTableColumn
rprSpanIntervalInMcastClassBEirFrames = _RprSpanIntervalInMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 19),
    _RprSpanIntervalInMcastClassBEirFrames_Type()
)
rprSpanIntervalInMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassBEirFrames.setDescription("The number of received (PHY to MAC) classB EIR multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalInMcastClassBEirOctets_Type = HCPerfIntervalCount
_RprSpanIntervalInMcastClassBEirOctets_Object = MibTableColumn
rprSpanIntervalInMcastClassBEirOctets = _RprSpanIntervalInMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 20),
    _RprSpanIntervalInMcastClassBEirOctets_Type()
)
rprSpanIntervalInMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassBEirOctets.setDescription("The number of received (PHY to MAC) classB EIR multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalInMcastClassCFrames_Type = HCPerfIntervalCount
_RprSpanIntervalInMcastClassCFrames_Object = MibTableColumn
rprSpanIntervalInMcastClassCFrames = _RprSpanIntervalInMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 21),
    _RprSpanIntervalInMcastClassCFrames_Type()
)
rprSpanIntervalInMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassCFrames.setDescription("The number of received (PHY to MAC) classC multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalInMcastClassCOctets_Type = HCPerfIntervalCount
_RprSpanIntervalInMcastClassCOctets_Object = MibTableColumn
rprSpanIntervalInMcastClassCOctets = _RprSpanIntervalInMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 22),
    _RprSpanIntervalInMcastClassCOctets_Type()
)
rprSpanIntervalInMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalInMcastClassCOctets.setDescription("The number of received (PHY to MAC) classC multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalOutUcastClassAFrames_Type = HCPerfIntervalCount
_RprSpanIntervalOutUcastClassAFrames_Object = MibTableColumn
rprSpanIntervalOutUcastClassAFrames = _RprSpanIntervalOutUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 23),
    _RprSpanIntervalOutUcastClassAFrames_Type()
)
rprSpanIntervalOutUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassAFrames.setDescription("The number of transmitted (MAC to PHY) classA unicast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalOutUcastClassAOctets_Type = HCPerfIntervalCount
_RprSpanIntervalOutUcastClassAOctets_Object = MibTableColumn
rprSpanIntervalOutUcastClassAOctets = _RprSpanIntervalOutUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 24),
    _RprSpanIntervalOutUcastClassAOctets_Type()
)
rprSpanIntervalOutUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassAOctets.setDescription("The number of transmitted (MAC to PHY) classA unicast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalOutUcastClassBCirFrames_Type = HCPerfIntervalCount
_RprSpanIntervalOutUcastClassBCirFrames_Object = MibTableColumn
rprSpanIntervalOutUcastClassBCirFrames = _RprSpanIntervalOutUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 25),
    _RprSpanIntervalOutUcastClassBCirFrames_Type()
)
rprSpanIntervalOutUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassBCirFrames.setDescription("The number of transmitted (MAC to PHY) classB CIR unicast frames, in a particular interval in the past 24 hours.")
_RprSpanIntervalOutUcastClassBCirOctets_Type = HCPerfIntervalCount
_RprSpanIntervalOutUcastClassBCirOctets_Object = MibTableColumn
rprSpanIntervalOutUcastClassBCirOctets = _RprSpanIntervalOutUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 26),
    _RprSpanIntervalOutUcastClassBCirOctets_Type()
)
rprSpanIntervalOutUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassBCirOctets.setDescription("The number of transmitted (MAC to PHY) classB CIR unicast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalOutUcastClassBEirFrames_Type = HCPerfIntervalCount
_RprSpanIntervalOutUcastClassBEirFrames_Object = MibTableColumn
rprSpanIntervalOutUcastClassBEirFrames = _RprSpanIntervalOutUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 27),
    _RprSpanIntervalOutUcastClassBEirFrames_Type()
)
rprSpanIntervalOutUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassBEirFrames.setDescription("The number of transmitted (MAC to PHY) classB EIR unicast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalOutUcastClassBEirOctets_Type = HCPerfIntervalCount
_RprSpanIntervalOutUcastClassBEirOctets_Object = MibTableColumn
rprSpanIntervalOutUcastClassBEirOctets = _RprSpanIntervalOutUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 28),
    _RprSpanIntervalOutUcastClassBEirOctets_Type()
)
rprSpanIntervalOutUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassBEirOctets.setDescription("The number of transmitted (MAC to PHY) classB EIR unicast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalOutUcastClassCFrames_Type = HCPerfIntervalCount
_RprSpanIntervalOutUcastClassCFrames_Object = MibTableColumn
rprSpanIntervalOutUcastClassCFrames = _RprSpanIntervalOutUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 29),
    _RprSpanIntervalOutUcastClassCFrames_Type()
)
rprSpanIntervalOutUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassCFrames.setDescription("The number of transmitted (MAC to PHY) classC unicast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalOutUcastClassCOctets_Type = HCPerfIntervalCount
_RprSpanIntervalOutUcastClassCOctets_Object = MibTableColumn
rprSpanIntervalOutUcastClassCOctets = _RprSpanIntervalOutUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 30),
    _RprSpanIntervalOutUcastClassCOctets_Type()
)
rprSpanIntervalOutUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutUcastClassCOctets.setDescription("The number of transmitted (MAC to PHY) classC unicast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalOutMcastClassAFrames_Type = HCPerfIntervalCount
_RprSpanIntervalOutMcastClassAFrames_Object = MibTableColumn
rprSpanIntervalOutMcastClassAFrames = _RprSpanIntervalOutMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 31),
    _RprSpanIntervalOutMcastClassAFrames_Type()
)
rprSpanIntervalOutMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassAFrames.setDescription("The number of transmitted (MAC to PHY) classA multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalOutMcastClassAOctets_Type = HCPerfIntervalCount
_RprSpanIntervalOutMcastClassAOctets_Object = MibTableColumn
rprSpanIntervalOutMcastClassAOctets = _RprSpanIntervalOutMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 32),
    _RprSpanIntervalOutMcastClassAOctets_Type()
)
rprSpanIntervalOutMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassAOctets.setDescription("The number of transmitted (MAC to PHY) classA multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalOutMcastClassBCirFrames_Type = HCPerfIntervalCount
_RprSpanIntervalOutMcastClassBCirFrames_Object = MibTableColumn
rprSpanIntervalOutMcastClassBCirFrames = _RprSpanIntervalOutMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 33),
    _RprSpanIntervalOutMcastClassBCirFrames_Type()
)
rprSpanIntervalOutMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassBCirFrames.setDescription("The number of transmitted (MAC to PHY) classB CIR multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalOutMcastClassBCirOctets_Type = HCPerfIntervalCount
_RprSpanIntervalOutMcastClassBCirOctets_Object = MibTableColumn
rprSpanIntervalOutMcastClassBCirOctets = _RprSpanIntervalOutMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 34),
    _RprSpanIntervalOutMcastClassBCirOctets_Type()
)
rprSpanIntervalOutMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassBCirOctets.setDescription("The number of transmitted (MAC to PHY) classB CIR multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalOutMcastClassBEirFrames_Type = HCPerfIntervalCount
_RprSpanIntervalOutMcastClassBEirFrames_Object = MibTableColumn
rprSpanIntervalOutMcastClassBEirFrames = _RprSpanIntervalOutMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 35),
    _RprSpanIntervalOutMcastClassBEirFrames_Type()
)
rprSpanIntervalOutMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassBEirFrames.setDescription("The number of transmitted (MAC to PHY) classB EIR multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalOutMcastClassBEirOctets_Type = HCPerfIntervalCount
_RprSpanIntervalOutMcastClassBEirOctets_Object = MibTableColumn
rprSpanIntervalOutMcastClassBEirOctets = _RprSpanIntervalOutMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 36),
    _RprSpanIntervalOutMcastClassBEirOctets_Type()
)
rprSpanIntervalOutMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassBEirOctets.setDescription("The number of transmitted (MAC to PHY) classB EIR multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprSpanIntervalOutMcastClassCFrames_Type = HCPerfIntervalCount
_RprSpanIntervalOutMcastClassCFrames_Object = MibTableColumn
rprSpanIntervalOutMcastClassCFrames = _RprSpanIntervalOutMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 37),
    _RprSpanIntervalOutMcastClassCFrames_Type()
)
rprSpanIntervalOutMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassCFrames.setDescription("The number of transmitted (MAC to PHY) classC multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprSpanIntervalOutMcastClassCOctets_Type = HCPerfIntervalCount
_RprSpanIntervalOutMcastClassCOctets_Object = MibTableColumn
rprSpanIntervalOutMcastClassCOctets = _RprSpanIntervalOutMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 2, 1, 38),
    _RprSpanIntervalOutMcastClassCOctets_Type()
)
rprSpanIntervalOutMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalOutMcastClassCOctets.setDescription("The number of transmitted (MAC to PHY) classC multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprSpanCountersDayTable_Object = MibTable
rprSpanCountersDayTable = _RprSpanCountersDayTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3)
)
if mibBuilder.loadTexts:
    rprSpanCountersDayTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCountersDayTable.setDescription("The RPR Mac Span Day Table contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprSpanCountersDayEntry_Object = MibTableRow
rprSpanCountersDayEntry = _RprSpanCountersDayEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1)
)
rprSpanCountersDayEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanDayIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanDaySpan"),
)
if mibBuilder.loadTexts:
    rprSpanCountersDayEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCountersDayEntry.setDescription("An entry in the RPR Span Day table.")
_RprSpanDayIfIndex_Type = InterfaceIndex
_RprSpanDayIfIndex_Object = MibTableColumn
rprSpanDayIfIndex = _RprSpanDayIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 1),
    _RprSpanDayIfIndex_Type()
)
rprSpanDayIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanDayIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanDaySpan_Type = RprSpan
_RprSpanDaySpan_Object = MibTableColumn
rprSpanDaySpan = _RprSpanDaySpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 2),
    _RprSpanDaySpan_Type()
)
rprSpanDaySpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanDaySpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDaySpan.setDescription("An indication of the span of the interface for which this row contains information.")
_RprSpanDayInUcastClassAFrames_Type = HCPerfTotalCount
_RprSpanDayInUcastClassAFrames_Object = MibTableColumn
rprSpanDayInUcastClassAFrames = _RprSpanDayInUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 3),
    _RprSpanDayInUcastClassAFrames_Type()
)
rprSpanDayInUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassAFrames.setDescription("The number of received (PHY to MAC) classA unicast frames.")
_RprSpanDayInUcastClassAOctets_Type = HCPerfTotalCount
_RprSpanDayInUcastClassAOctets_Object = MibTableColumn
rprSpanDayInUcastClassAOctets = _RprSpanDayInUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 4),
    _RprSpanDayInUcastClassAOctets_Type()
)
rprSpanDayInUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassAOctets.setDescription("The number of received (PHY to MAC) classA unicast octets.")
_RprSpanDayInUcastClassBCirFrames_Type = HCPerfTotalCount
_RprSpanDayInUcastClassBCirFrames_Object = MibTableColumn
rprSpanDayInUcastClassBCirFrames = _RprSpanDayInUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 5),
    _RprSpanDayInUcastClassBCirFrames_Type()
)
rprSpanDayInUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassBCirFrames.setDescription("The number of received (PHY to MAC) classB CIR unicast frames.")
_RprSpanDayInUcastClassBCirOctets_Type = HCPerfTotalCount
_RprSpanDayInUcastClassBCirOctets_Object = MibTableColumn
rprSpanDayInUcastClassBCirOctets = _RprSpanDayInUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 6),
    _RprSpanDayInUcastClassBCirOctets_Type()
)
rprSpanDayInUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassBCirOctets.setDescription("The number of received (PHY to MAC) classB CIR unicast octets.")
_RprSpanDayInUcastClassBEirFrames_Type = HCPerfTotalCount
_RprSpanDayInUcastClassBEirFrames_Object = MibTableColumn
rprSpanDayInUcastClassBEirFrames = _RprSpanDayInUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 7),
    _RprSpanDayInUcastClassBEirFrames_Type()
)
rprSpanDayInUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassBEirFrames.setDescription("The number of received (PHY to MAC) classB EIR unicast frames.")
_RprSpanDayInUcastClassBEirOctets_Type = HCPerfTotalCount
_RprSpanDayInUcastClassBEirOctets_Object = MibTableColumn
rprSpanDayInUcastClassBEirOctets = _RprSpanDayInUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 8),
    _RprSpanDayInUcastClassBEirOctets_Type()
)
rprSpanDayInUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassBEirOctets.setDescription("The number of received (PHY to MAC) classB EIR unicast octets.")
_RprSpanDayInUcastClassCFrames_Type = HCPerfTotalCount
_RprSpanDayInUcastClassCFrames_Object = MibTableColumn
rprSpanDayInUcastClassCFrames = _RprSpanDayInUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 9),
    _RprSpanDayInUcastClassCFrames_Type()
)
rprSpanDayInUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassCFrames.setDescription("The number of received (PHY to MAC) classC unicast frames.")
_RprSpanDayInUcastClassCOctets_Type = HCPerfTotalCount
_RprSpanDayInUcastClassCOctets_Object = MibTableColumn
rprSpanDayInUcastClassCOctets = _RprSpanDayInUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 10),
    _RprSpanDayInUcastClassCOctets_Type()
)
rprSpanDayInUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInUcastClassCOctets.setDescription("The number of received (PHY to MAC) classC unicast octets.")
_RprSpanDayInMcastClassAFrames_Type = HCPerfTotalCount
_RprSpanDayInMcastClassAFrames_Object = MibTableColumn
rprSpanDayInMcastClassAFrames = _RprSpanDayInMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 11),
    _RprSpanDayInMcastClassAFrames_Type()
)
rprSpanDayInMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassAFrames.setDescription("The number of received (PHY to MAC) classA multicast and broadcast frames")
_RprSpanDayInMcastClassAOctets_Type = HCPerfTotalCount
_RprSpanDayInMcastClassAOctets_Object = MibTableColumn
rprSpanDayInMcastClassAOctets = _RprSpanDayInMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 12),
    _RprSpanDayInMcastClassAOctets_Type()
)
rprSpanDayInMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassAOctets.setDescription("The number of received (PHY to MAC) classA multicast and broadcast octets")
_RprSpanDayInMcastClassBCirFrames_Type = HCPerfTotalCount
_RprSpanDayInMcastClassBCirFrames_Object = MibTableColumn
rprSpanDayInMcastClassBCirFrames = _RprSpanDayInMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 13),
    _RprSpanDayInMcastClassBCirFrames_Type()
)
rprSpanDayInMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassBCirFrames.setDescription("The number of received (PHY to MAC) classB CIR multicast and broadcast frames")
_RprSpanDayInMcastClassBCirOctets_Type = HCPerfTotalCount
_RprSpanDayInMcastClassBCirOctets_Object = MibTableColumn
rprSpanDayInMcastClassBCirOctets = _RprSpanDayInMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 14),
    _RprSpanDayInMcastClassBCirOctets_Type()
)
rprSpanDayInMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassBCirOctets.setDescription("The number of received (PHY to MAC) classB CIR multicast and broadcast octets")
_RprSpanDayInMcastClassBEirFrames_Type = HCPerfTotalCount
_RprSpanDayInMcastClassBEirFrames_Object = MibTableColumn
rprSpanDayInMcastClassBEirFrames = _RprSpanDayInMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 15),
    _RprSpanDayInMcastClassBEirFrames_Type()
)
rprSpanDayInMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassBEirFrames.setDescription("The number of received (PHY to MAC) classB EIR multicast and broadcast frames")
_RprSpanDayInMcastClassBEirOctets_Type = HCPerfTotalCount
_RprSpanDayInMcastClassBEirOctets_Object = MibTableColumn
rprSpanDayInMcastClassBEirOctets = _RprSpanDayInMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 16),
    _RprSpanDayInMcastClassBEirOctets_Type()
)
rprSpanDayInMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassBEirOctets.setDescription("The number of received (PHY to MAC) classB EIR multicast and broadcast octets")
_RprSpanDayInMcastClassCFrames_Type = HCPerfTotalCount
_RprSpanDayInMcastClassCFrames_Object = MibTableColumn
rprSpanDayInMcastClassCFrames = _RprSpanDayInMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 17),
    _RprSpanDayInMcastClassCFrames_Type()
)
rprSpanDayInMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassCFrames.setDescription("The number of received (PHY to MAC) classC multicast and broadcast frames")
_RprSpanDayInMcastClassCOctets_Type = HCPerfTotalCount
_RprSpanDayInMcastClassCOctets_Object = MibTableColumn
rprSpanDayInMcastClassCOctets = _RprSpanDayInMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 18),
    _RprSpanDayInMcastClassCOctets_Type()
)
rprSpanDayInMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayInMcastClassCOctets.setDescription("The number of received (PHY to MAC) classC multicast and broadcast octets")
_RprSpanDayOutUcastClassAFrames_Type = HCPerfTotalCount
_RprSpanDayOutUcastClassAFrames_Object = MibTableColumn
rprSpanDayOutUcastClassAFrames = _RprSpanDayOutUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 19),
    _RprSpanDayOutUcastClassAFrames_Type()
)
rprSpanDayOutUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassAFrames.setDescription("The number of transmitted (MAC to PHY) classA unicast frames.")
_RprSpanDayOutUcastClassAOctets_Type = HCPerfTotalCount
_RprSpanDayOutUcastClassAOctets_Object = MibTableColumn
rprSpanDayOutUcastClassAOctets = _RprSpanDayOutUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 20),
    _RprSpanDayOutUcastClassAOctets_Type()
)
rprSpanDayOutUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassAOctets.setDescription("The number of transmitted (MAC to PHY) classA unicast octets.")
_RprSpanDayOutUcastClassBCirFrames_Type = HCPerfTotalCount
_RprSpanDayOutUcastClassBCirFrames_Object = MibTableColumn
rprSpanDayOutUcastClassBCirFrames = _RprSpanDayOutUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 21),
    _RprSpanDayOutUcastClassBCirFrames_Type()
)
rprSpanDayOutUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassBCirFrames.setDescription("The number of transmitted (MAC to PHY) classB CIR unicast frames.")
_RprSpanDayOutUcastClassBCirOctets_Type = HCPerfTotalCount
_RprSpanDayOutUcastClassBCirOctets_Object = MibTableColumn
rprSpanDayOutUcastClassBCirOctets = _RprSpanDayOutUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 22),
    _RprSpanDayOutUcastClassBCirOctets_Type()
)
rprSpanDayOutUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassBCirOctets.setDescription("The number of transmitted (MAC to PHY) classB CIR unicast octets.")
_RprSpanDayOutUcastClassBEirFrames_Type = HCPerfTotalCount
_RprSpanDayOutUcastClassBEirFrames_Object = MibTableColumn
rprSpanDayOutUcastClassBEirFrames = _RprSpanDayOutUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 23),
    _RprSpanDayOutUcastClassBEirFrames_Type()
)
rprSpanDayOutUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassBEirFrames.setDescription("The number of transmitted (MAC to PHY) classB EIR unicast frames")
_RprSpanDayOutUcastClassBEirOctets_Type = HCPerfTotalCount
_RprSpanDayOutUcastClassBEirOctets_Object = MibTableColumn
rprSpanDayOutUcastClassBEirOctets = _RprSpanDayOutUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 24),
    _RprSpanDayOutUcastClassBEirOctets_Type()
)
rprSpanDayOutUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassBEirOctets.setDescription("The number of transmitted (MAC to PHY) classB EIR unicast octets")
_RprSpanDayOutUcastClassCFrames_Type = HCPerfTotalCount
_RprSpanDayOutUcastClassCFrames_Object = MibTableColumn
rprSpanDayOutUcastClassCFrames = _RprSpanDayOutUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 25),
    _RprSpanDayOutUcastClassCFrames_Type()
)
rprSpanDayOutUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassCFrames.setDescription("The number of transmitted (MAC to PHY) classC unicast frames")
_RprSpanDayOutUcastClassCOctets_Type = HCPerfTotalCount
_RprSpanDayOutUcastClassCOctets_Object = MibTableColumn
rprSpanDayOutUcastClassCOctets = _RprSpanDayOutUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 26),
    _RprSpanDayOutUcastClassCOctets_Type()
)
rprSpanDayOutUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutUcastClassCOctets.setDescription("The number of transmitted (MAC to PHY) classC unicast octets")
_RprSpanDayOutMcastClassAFrames_Type = HCPerfTotalCount
_RprSpanDayOutMcastClassAFrames_Object = MibTableColumn
rprSpanDayOutMcastClassAFrames = _RprSpanDayOutMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 27),
    _RprSpanDayOutMcastClassAFrames_Type()
)
rprSpanDayOutMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassAFrames.setDescription("The number of transmitted (MAC to PHY) classA multicast and broadcast frames.")
_RprSpanDayOutMcastClassAOctets_Type = HCPerfTotalCount
_RprSpanDayOutMcastClassAOctets_Object = MibTableColumn
rprSpanDayOutMcastClassAOctets = _RprSpanDayOutMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 28),
    _RprSpanDayOutMcastClassAOctets_Type()
)
rprSpanDayOutMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassAOctets.setDescription("The number of transmitted (MAC to PHY) classA multicast and broadcast octets.")
_RprSpanDayOutMcastClassBCirFrames_Type = HCPerfTotalCount
_RprSpanDayOutMcastClassBCirFrames_Object = MibTableColumn
rprSpanDayOutMcastClassBCirFrames = _RprSpanDayOutMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 29),
    _RprSpanDayOutMcastClassBCirFrames_Type()
)
rprSpanDayOutMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassBCirFrames.setDescription("The number of transmitted (MAC to PHY) classB CIR multicast and broadcast frames.")
_RprSpanDayOutMcastClassBCirOctets_Type = HCPerfTotalCount
_RprSpanDayOutMcastClassBCirOctets_Object = MibTableColumn
rprSpanDayOutMcastClassBCirOctets = _RprSpanDayOutMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 30),
    _RprSpanDayOutMcastClassBCirOctets_Type()
)
rprSpanDayOutMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassBCirOctets.setDescription("The number of transmitted (MAC to PHY) classB CIR multicast and broadcast octets.")
_RprSpanDayOutMcastClassBEirFrames_Type = HCPerfTotalCount
_RprSpanDayOutMcastClassBEirFrames_Object = MibTableColumn
rprSpanDayOutMcastClassBEirFrames = _RprSpanDayOutMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 31),
    _RprSpanDayOutMcastClassBEirFrames_Type()
)
rprSpanDayOutMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassBEirFrames.setDescription("The number of transmitted (MAC to PHY) classB EIR multicast and broadcast frames.")
_RprSpanDayOutMcastClassBEirOctets_Type = HCPerfTotalCount
_RprSpanDayOutMcastClassBEirOctets_Object = MibTableColumn
rprSpanDayOutMcastClassBEirOctets = _RprSpanDayOutMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 32),
    _RprSpanDayOutMcastClassBEirOctets_Type()
)
rprSpanDayOutMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassBEirOctets.setDescription("The number of transmitted (MAC to PHY) classB EIR multicast and broadcast octets.")
_RprSpanDayOutMcastClassCFrames_Type = HCPerfTotalCount
_RprSpanDayOutMcastClassCFrames_Object = MibTableColumn
rprSpanDayOutMcastClassCFrames = _RprSpanDayOutMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 33),
    _RprSpanDayOutMcastClassCFrames_Type()
)
rprSpanDayOutMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassCFrames.setDescription("The number of transmitted (MAC to PHY) classC multicast and broadcast frames.")
_RprSpanDayOutMcastClassCOctets_Type = HCPerfTotalCount
_RprSpanDayOutMcastClassCOctets_Object = MibTableColumn
rprSpanDayOutMcastClassCOctets = _RprSpanDayOutMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 3, 1, 34),
    _RprSpanDayOutMcastClassCOctets_Type()
)
rprSpanDayOutMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayOutMcastClassCOctets.setDescription("The number of transmitted (MAC to PHY) classC multicast and broadcast octets.")
_RprSpanCountersStatsTable_Object = MibTable
rprSpanCountersStatsTable = _RprSpanCountersStatsTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4)
)
if mibBuilder.loadTexts:
    rprSpanCountersStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCountersStatsTable.setDescription("The RPR Mac Span interface total counters table. The DiscontinuityTime for this table is indicated by ifCounterDiscontinuityTime defined in ifXTable. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprSpanCountersStatsEntry_Object = MibTableRow
rprSpanCountersStatsEntry = _RprSpanCountersStatsEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1)
)
rprSpanCountersStatsEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanStatsIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanStatsSpan"),
)
if mibBuilder.loadTexts:
    rprSpanCountersStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCountersStatsEntry.setDescription("An entry in the span stats table.")
_RprSpanStatsIfIndex_Type = InterfaceIndex
_RprSpanStatsIfIndex_Object = MibTableColumn
rprSpanStatsIfIndex = _RprSpanStatsIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 1),
    _RprSpanStatsIfIndex_Type()
)
rprSpanStatsIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanStatsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanStatsSpan_Type = RprSpan
_RprSpanStatsSpan_Object = MibTableColumn
rprSpanStatsSpan = _RprSpanStatsSpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 2),
    _RprSpanStatsSpan_Type()
)
rprSpanStatsSpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanStatsSpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsSpan.setReference("IEEE 802.17 Subclause 7.2.2, myRi")
if mibBuilder.loadTexts:
    rprSpanStatsSpan.setDescription("An indication of the span of the interface for which this row contains information.")
_RprSpanStatsInUcastClassAFrames_Type = Counter64
_RprSpanStatsInUcastClassAFrames_Object = MibTableColumn
rprSpanStatsInUcastClassAFrames = _RprSpanStatsInUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 3),
    _RprSpanStatsInUcastClassAFrames_Type()
)
rprSpanStatsInUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassAFrames.setReference("IEEE 802.17 Subclause 7.2.5, rxUcastClassAFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassAFrames.setDescription("The number of received (PHY to MAC) classA unicast frames.")
_RprSpanStatsInUcastClassAOctets_Type = Counter64
_RprSpanStatsInUcastClassAOctets_Object = MibTableColumn
rprSpanStatsInUcastClassAOctets = _RprSpanStatsInUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 4),
    _RprSpanStatsInUcastClassAOctets_Type()
)
rprSpanStatsInUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassAOctets.setReference("IEEE 802.17 Subclause 7.2.5, rxUcastClassABytes")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassAOctets.setDescription("The number of received (PHY to MAC) classA unicast octets.")
_RprSpanStatsInUcastClassBCirFrames_Type = Counter64
_RprSpanStatsInUcastClassBCirFrames_Object = MibTableColumn
rprSpanStatsInUcastClassBCirFrames = _RprSpanStatsInUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 5),
    _RprSpanStatsInUcastClassBCirFrames_Type()
)
rprSpanStatsInUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBCirFrames.setReference("IEEE 802.17 Subclause 7.2.5, rxUcastClassBCirFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBCirFrames.setDescription("The number of received (PHY to MAC) classB CIR unicast frames.")
_RprSpanStatsInUcastClassBCirOctets_Type = Counter64
_RprSpanStatsInUcastClassBCirOctets_Object = MibTableColumn
rprSpanStatsInUcastClassBCirOctets = _RprSpanStatsInUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 6),
    _RprSpanStatsInUcastClassBCirOctets_Type()
)
rprSpanStatsInUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBCirOctets.setReference("IEEE 802.17 Subclause 7.2.5, rxUcastClassBCirBytes")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBCirOctets.setDescription("The number of received (PHY to MAC) classB CIR unicast octets.")
_RprSpanStatsInUcastClassBEirFrames_Type = Counter64
_RprSpanStatsInUcastClassBEirFrames_Object = MibTableColumn
rprSpanStatsInUcastClassBEirFrames = _RprSpanStatsInUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 7),
    _RprSpanStatsInUcastClassBEirFrames_Type()
)
rprSpanStatsInUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBEirFrames.setReference("IEEE 802.17 Subclause 7.2.5, rxUcastClassBEirFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBEirFrames.setDescription("The number of received (PHY to MAC) classB EIR unicast frames.")
_RprSpanStatsInUcastClassBEirOctets_Type = Counter64
_RprSpanStatsInUcastClassBEirOctets_Object = MibTableColumn
rprSpanStatsInUcastClassBEirOctets = _RprSpanStatsInUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 8),
    _RprSpanStatsInUcastClassBEirOctets_Type()
)
rprSpanStatsInUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBEirOctets.setReference("IEEE 802.17 Subclause 7.2.5, rxUcastClassBEirBytes")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassBEirOctets.setDescription("The number of received (PHY to MAC) classB EIR unicast octets.")
_RprSpanStatsInUcastClassCFrames_Type = Counter64
_RprSpanStatsInUcastClassCFrames_Object = MibTableColumn
rprSpanStatsInUcastClassCFrames = _RprSpanStatsInUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 9),
    _RprSpanStatsInUcastClassCFrames_Type()
)
rprSpanStatsInUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassCFrames.setReference("IEEE 802.17 Subclause 7.2.5, rxUcastClassCFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassCFrames.setDescription("The number of received (PHY to MAC) classC unicast frames.")
_RprSpanStatsInUcastClassCOctets_Type = Counter64
_RprSpanStatsInUcastClassCOctets_Object = MibTableColumn
rprSpanStatsInUcastClassCOctets = _RprSpanStatsInUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 10),
    _RprSpanStatsInUcastClassCOctets_Type()
)
rprSpanStatsInUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassCOctets.setReference("IEEE 802.17 Subclause 7.2.5, rxUcastClassCBytes")
if mibBuilder.loadTexts:
    rprSpanStatsInUcastClassCOctets.setDescription("The number of received (PHY to MAC) classC unicast octets.")
_RprSpanStatsInMcastClassAFrames_Type = Counter64
_RprSpanStatsInMcastClassAFrames_Object = MibTableColumn
rprSpanStatsInMcastClassAFrames = _RprSpanStatsInMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 11),
    _RprSpanStatsInMcastClassAFrames_Type()
)
rprSpanStatsInMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassAFrames.setReference("IEEE 802.17 Subclause 7.2.5, rxMcastClassAFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassAFrames.setDescription("The number of received (PHY to MAC) classA multicast and broadcast frames")
_RprSpanStatsInMcastClassAOctets_Type = Counter64
_RprSpanStatsInMcastClassAOctets_Object = MibTableColumn
rprSpanStatsInMcastClassAOctets = _RprSpanStatsInMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 12),
    _RprSpanStatsInMcastClassAOctets_Type()
)
rprSpanStatsInMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassAOctets.setReference("IEEE 802.17 Subclause 7.2.5, rxMcastClassABytes")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassAOctets.setDescription("The number of received (PHY to MAC) classA multicast and broadcast octets")
_RprSpanStatsInMcastClassBCirFrames_Type = Counter64
_RprSpanStatsInMcastClassBCirFrames_Object = MibTableColumn
rprSpanStatsInMcastClassBCirFrames = _RprSpanStatsInMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 13),
    _RprSpanStatsInMcastClassBCirFrames_Type()
)
rprSpanStatsInMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBCirFrames.setReference("IEEE 802.17 Subclause 7.2.5, rxMcastClassBCirFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBCirFrames.setDescription("The number of received (PHY to MAC) classB CIR multicast and broadcast frames")
_RprSpanStatsInMcastClassBCirOctets_Type = Counter64
_RprSpanStatsInMcastClassBCirOctets_Object = MibTableColumn
rprSpanStatsInMcastClassBCirOctets = _RprSpanStatsInMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 14),
    _RprSpanStatsInMcastClassBCirOctets_Type()
)
rprSpanStatsInMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBCirOctets.setReference("IEEE 802.17 Subclause 7.2.5, rxMcastClassBCirBytes")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBCirOctets.setDescription("The number of received (PHY to MAC) classB CIR multicast and broadcast octets")
_RprSpanStatsInMcastClassBEirFrames_Type = Counter64
_RprSpanStatsInMcastClassBEirFrames_Object = MibTableColumn
rprSpanStatsInMcastClassBEirFrames = _RprSpanStatsInMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 15),
    _RprSpanStatsInMcastClassBEirFrames_Type()
)
rprSpanStatsInMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBEirFrames.setReference("IEEE 802.17 Subclause 7.2.5, rxMcastClassBEirFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBEirFrames.setDescription("The number of received (PHY to MAC) classB EIR multicast and broadcast frames")
_RprSpanStatsInMcastClassBEirOctets_Type = Counter64
_RprSpanStatsInMcastClassBEirOctets_Object = MibTableColumn
rprSpanStatsInMcastClassBEirOctets = _RprSpanStatsInMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 16),
    _RprSpanStatsInMcastClassBEirOctets_Type()
)
rprSpanStatsInMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBEirOctets.setReference("IEEE 802.17 Subclause 7.2.5, rxMcastClassBEirBytes")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassBEirOctets.setDescription("The number of received (PHY to MAC) classB EIR multicast and broadcast octets")
_RprSpanStatsInMcastClassCFrames_Type = Counter64
_RprSpanStatsInMcastClassCFrames_Object = MibTableColumn
rprSpanStatsInMcastClassCFrames = _RprSpanStatsInMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 17),
    _RprSpanStatsInMcastClassCFrames_Type()
)
rprSpanStatsInMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassCFrames.setReference("IEEE 802.17 Subclause 7.2.5, rxMcastClassCFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassCFrames.setDescription("The number of received (PHY to MAC) classC multicast and broadcast frames")
_RprSpanStatsInMcastClassCOctets_Type = Counter64
_RprSpanStatsInMcastClassCOctets_Object = MibTableColumn
rprSpanStatsInMcastClassCOctets = _RprSpanStatsInMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 18),
    _RprSpanStatsInMcastClassCOctets_Type()
)
rprSpanStatsInMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassCOctets.setReference("IEEE 802.17 Subclause 7.2.5, rxMcastClassCBytes")
if mibBuilder.loadTexts:
    rprSpanStatsInMcastClassCOctets.setDescription("The number of received (PHY to MAC) classC multicast and broadcast octets")
_RprSpanStatsInCtrlFrames_Type = Counter64
_RprSpanStatsInCtrlFrames_Object = MibTableColumn
rprSpanStatsInCtrlFrames = _RprSpanStatsInCtrlFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 19),
    _RprSpanStatsInCtrlFrames_Type()
)
rprSpanStatsInCtrlFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInCtrlFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInCtrlFrames.setReference("IEEE 802.17 Subclause 7.2.5, toCtrlFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInCtrlFrames.setDescription("The number of received (PHY to MAC) control frames processed by this MAC. This does not include control frames in transit, i.e. a multicast control frame received from a ringlet will be counted as In but not Out. This does not include Fairness or idle frames.")
_RprSpanStatsInOamEchoFrames_Type = Counter64
_RprSpanStatsInOamEchoFrames_Object = MibTableColumn
rprSpanStatsInOamEchoFrames = _RprSpanStatsInOamEchoFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 20),
    _RprSpanStatsInOamEchoFrames_Type()
)
rprSpanStatsInOamEchoFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInOamEchoFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInOamEchoFrames.setReference("IEEE 802.17 Subclause 7.2.5, toCtrlOamEchoFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInOamEchoFrames.setDescription("The number of received (PHY to MAC) OAM echo frames processed by this MAC.")
_RprSpanStatsInOamFlushFrames_Type = Counter64
_RprSpanStatsInOamFlushFrames_Object = MibTableColumn
rprSpanStatsInOamFlushFrames = _RprSpanStatsInOamFlushFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 21),
    _RprSpanStatsInOamFlushFrames_Type()
)
rprSpanStatsInOamFlushFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInOamFlushFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInOamFlushFrames.setReference("IEEE 802.17 Subclause 7.2.5, toCtrlOamFlushFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInOamFlushFrames.setDescription("The number of received (PHY to MAC) OAM flush frames processed by this MAC.")
_RprSpanStatsInOamOrgFrames_Type = Counter64
_RprSpanStatsInOamOrgFrames_Object = MibTableColumn
rprSpanStatsInOamOrgFrames = _RprSpanStatsInOamOrgFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 22),
    _RprSpanStatsInOamOrgFrames_Type()
)
rprSpanStatsInOamOrgFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInOamOrgFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInOamOrgFrames.setReference("IEEE 802.17 Subclause 7.2.5, toCtrlOamOrgFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInOamOrgFrames.setDescription("The number of received (PHY to MAC) OAM Org frames processed by this MAC.")
_RprSpanStatsInTopoAtdFrames_Type = Counter64
_RprSpanStatsInTopoAtdFrames_Object = MibTableColumn
rprSpanStatsInTopoAtdFrames = _RprSpanStatsInTopoAtdFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 23),
    _RprSpanStatsInTopoAtdFrames_Type()
)
rprSpanStatsInTopoAtdFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoAtdFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoAtdFrames.setReference("IEEE 802.17 Subclause 7.2.5, toCtrlTopoATDFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoAtdFrames.setDescription("The number of received (PHY to MAC) Topology ATD frames processed by this MAC.")
_RprSpanStatsInTopoChkSumFrames_Type = Counter64
_RprSpanStatsInTopoChkSumFrames_Object = MibTableColumn
rprSpanStatsInTopoChkSumFrames = _RprSpanStatsInTopoChkSumFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 24),
    _RprSpanStatsInTopoChkSumFrames_Type()
)
rprSpanStatsInTopoChkSumFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoChkSumFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoChkSumFrames.setReference("IEEE 802.17 Subclause 7.2.5, toCtrlTopoSumFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoChkSumFrames.setDescription("The number of received (PHY to MAC) topology checksum frames processed by this MAC.")
_RprSpanStatsInTopoTpFrames_Type = Counter64
_RprSpanStatsInTopoTpFrames_Object = MibTableColumn
rprSpanStatsInTopoTpFrames = _RprSpanStatsInTopoTpFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 25),
    _RprSpanStatsInTopoTpFrames_Type()
)
rprSpanStatsInTopoTpFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoTpFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoTpFrames.setReference("IEEE 802.17 Subclause 7.2.5, toCtrlTopoTPFrames")
if mibBuilder.loadTexts:
    rprSpanStatsInTopoTpFrames.setDescription("The number of received (PHY to MAC) topology TP frames processed by this MAC.")
_RprSpanStatsOutUcastClassAFrames_Type = Counter64
_RprSpanStatsOutUcastClassAFrames_Object = MibTableColumn
rprSpanStatsOutUcastClassAFrames = _RprSpanStatsOutUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 26),
    _RprSpanStatsOutUcastClassAFrames_Type()
)
rprSpanStatsOutUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassAFrames.setReference("IEEE 802.17 Subclause 7.2.5, txUcastClassAFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassAFrames.setDescription("The number of transmitted (MAC to PHY) classA unicast frames.")
_RprSpanStatsOutUcastClassAOctets_Type = Counter64
_RprSpanStatsOutUcastClassAOctets_Object = MibTableColumn
rprSpanStatsOutUcastClassAOctets = _RprSpanStatsOutUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 27),
    _RprSpanStatsOutUcastClassAOctets_Type()
)
rprSpanStatsOutUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassAOctets.setReference("IEEE 802.17 Subclause 7.2.5, txUcastClassABytes")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassAOctets.setDescription("The number of transmitted (MAC to PHY) classA unicast octets.")
_RprSpanStatsOutUcastClassBCirFrames_Type = Counter64
_RprSpanStatsOutUcastClassBCirFrames_Object = MibTableColumn
rprSpanStatsOutUcastClassBCirFrames = _RprSpanStatsOutUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 28),
    _RprSpanStatsOutUcastClassBCirFrames_Type()
)
rprSpanStatsOutUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBCirFrames.setReference("IEEE 802.17 Subclause 7.2.5, txUcastClassBCirFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBCirFrames.setDescription("The number of transmitted (MAC to PHY) classB CIR unicast frames.")
_RprSpanStatsOutUcastClassBCirOctets_Type = Counter64
_RprSpanStatsOutUcastClassBCirOctets_Object = MibTableColumn
rprSpanStatsOutUcastClassBCirOctets = _RprSpanStatsOutUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 29),
    _RprSpanStatsOutUcastClassBCirOctets_Type()
)
rprSpanStatsOutUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBCirOctets.setReference("IEEE 802.17 Subclause 7.2.5, txUcastClassBCirBytes")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBCirOctets.setDescription("The number of transmitted (MAC to PHY) classB CIR unicast octets.")
_RprSpanStatsOutUcastClassBEirFrames_Type = Counter64
_RprSpanStatsOutUcastClassBEirFrames_Object = MibTableColumn
rprSpanStatsOutUcastClassBEirFrames = _RprSpanStatsOutUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 30),
    _RprSpanStatsOutUcastClassBEirFrames_Type()
)
rprSpanStatsOutUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBEirFrames.setReference("IEEE 802.17 Subclause 7.2.5, txUcastClassBEirFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBEirFrames.setDescription("The number of transmitted (MAC to PHY) classB EIR unicast frames")
_RprSpanStatsOutUcastClassBEirOctets_Type = Counter64
_RprSpanStatsOutUcastClassBEirOctets_Object = MibTableColumn
rprSpanStatsOutUcastClassBEirOctets = _RprSpanStatsOutUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 31),
    _RprSpanStatsOutUcastClassBEirOctets_Type()
)
rprSpanStatsOutUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBEirOctets.setReference("IEEE 802.17 Subclause 7.2.5, txUcastClassBEirBytes")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassBEirOctets.setDescription("The number of transmitted (MAC to PHY) classB EIR unicast octets")
_RprSpanStatsOutUcastClassCFrames_Type = Counter64
_RprSpanStatsOutUcastClassCFrames_Object = MibTableColumn
rprSpanStatsOutUcastClassCFrames = _RprSpanStatsOutUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 32),
    _RprSpanStatsOutUcastClassCFrames_Type()
)
rprSpanStatsOutUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassCFrames.setReference("IEEE 802.17 Subclause 7.2.5, txUcastClassCFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassCFrames.setDescription("The number of transmitted (MAC to PHY) classC unicast frames")
_RprSpanStatsOutUcastClassCOctets_Type = Counter64
_RprSpanStatsOutUcastClassCOctets_Object = MibTableColumn
rprSpanStatsOutUcastClassCOctets = _RprSpanStatsOutUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 33),
    _RprSpanStatsOutUcastClassCOctets_Type()
)
rprSpanStatsOutUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassCOctets.setReference("IEEE 802.17 Subclause 7.2.5, txUcastClassCBytes")
if mibBuilder.loadTexts:
    rprSpanStatsOutUcastClassCOctets.setDescription("The number of transmitted (MAC to PHY) classC unicast octets")
_RprSpanStatsOutMcastClassAFrames_Type = Counter64
_RprSpanStatsOutMcastClassAFrames_Object = MibTableColumn
rprSpanStatsOutMcastClassAFrames = _RprSpanStatsOutMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 34),
    _RprSpanStatsOutMcastClassAFrames_Type()
)
rprSpanStatsOutMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassAFrames.setReference("IEEE 802.17 Subclause 7.2.5, txMcastClassAFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassAFrames.setDescription("The number of transmitted (MAC to PHY) classA multicast and broadcast frames.")
_RprSpanStatsOutMcastClassAOctets_Type = Counter64
_RprSpanStatsOutMcastClassAOctets_Object = MibTableColumn
rprSpanStatsOutMcastClassAOctets = _RprSpanStatsOutMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 35),
    _RprSpanStatsOutMcastClassAOctets_Type()
)
rprSpanStatsOutMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassAOctets.setReference("IEEE 802.17 Subclause 7.2.5, txMcastClassABytes")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassAOctets.setDescription("The number of transmitted (MAC to PHY) classA multicast and broadcast octets.")
_RprSpanStatsOutMcastClassBCirFrames_Type = Counter64
_RprSpanStatsOutMcastClassBCirFrames_Object = MibTableColumn
rprSpanStatsOutMcastClassBCirFrames = _RprSpanStatsOutMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 36),
    _RprSpanStatsOutMcastClassBCirFrames_Type()
)
rprSpanStatsOutMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBCirFrames.setReference("IEEE 802.17 Subclause 7.2.5, txMcastClassBCirFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBCirFrames.setDescription("The number of transmitted (MAC to PHY) classB CIR multicast and broadcast frames.")
_RprSpanStatsOutMcastClassBCirOctets_Type = Counter64
_RprSpanStatsOutMcastClassBCirOctets_Object = MibTableColumn
rprSpanStatsOutMcastClassBCirOctets = _RprSpanStatsOutMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 37),
    _RprSpanStatsOutMcastClassBCirOctets_Type()
)
rprSpanStatsOutMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBCirOctets.setReference("IEEE 802.17 Subclause 7.2.5, txMcastClassBCirBytes")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBCirOctets.setDescription("The number of transmitted (MAC to PHY) classB CIR multicast and broadcast octets.")
_RprSpanStatsOutMcastClassBEirFrames_Type = Counter64
_RprSpanStatsOutMcastClassBEirFrames_Object = MibTableColumn
rprSpanStatsOutMcastClassBEirFrames = _RprSpanStatsOutMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 38),
    _RprSpanStatsOutMcastClassBEirFrames_Type()
)
rprSpanStatsOutMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBEirFrames.setReference("IEEE 802.17 Subclause 7.2.5, txMcastClassBEirFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBEirFrames.setDescription("The number of transmitted (MAC to PHY) classB EIR multicast and broadcast frames.")
_RprSpanStatsOutMcastClassBEirOctets_Type = Counter64
_RprSpanStatsOutMcastClassBEirOctets_Object = MibTableColumn
rprSpanStatsOutMcastClassBEirOctets = _RprSpanStatsOutMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 39),
    _RprSpanStatsOutMcastClassBEirOctets_Type()
)
rprSpanStatsOutMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBEirOctets.setReference("IEEE 802.17 Subclause 7.2.5, txMcastClassBEirBytes")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassBEirOctets.setDescription("The number of transmitted (MAC to PHY) classB EIR multicast and broadcast octets.")
_RprSpanStatsOutMcastClassCFrames_Type = Counter64
_RprSpanStatsOutMcastClassCFrames_Object = MibTableColumn
rprSpanStatsOutMcastClassCFrames = _RprSpanStatsOutMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 40),
    _RprSpanStatsOutMcastClassCFrames_Type()
)
rprSpanStatsOutMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassCFrames.setReference("IEEE 802.17 Subclause 7.2.5, txMcastClassCFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassCFrames.setDescription("The number of transmitted (MAC to PHY) classC multicast and broadcast frames.")
_RprSpanStatsOutMcastClassCOctets_Type = Counter64
_RprSpanStatsOutMcastClassCOctets_Object = MibTableColumn
rprSpanStatsOutMcastClassCOctets = _RprSpanStatsOutMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 41),
    _RprSpanStatsOutMcastClassCOctets_Type()
)
rprSpanStatsOutMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassCOctets.setReference("IEEE 802.17 Subclause 7.2.5, txMcastClassCBytes")
if mibBuilder.loadTexts:
    rprSpanStatsOutMcastClassCOctets.setDescription("The number of transmitted (MAC to PHY) classC multicast and broadcast octets.")
_RprSpanStatsOutCtrlFrames_Type = Counter64
_RprSpanStatsOutCtrlFrames_Object = MibTableColumn
rprSpanStatsOutCtrlFrames = _RprSpanStatsOutCtrlFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 42),
    _RprSpanStatsOutCtrlFrames_Type()
)
rprSpanStatsOutCtrlFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutCtrlFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutCtrlFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromCtrlFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutCtrlFrames.setDescription("The number of transmitted (MAC to PHY) control frames generated by this MAC. This does not include control frames in transit, i.e. a multicast control frame received from a ringlet will be counted as In but not Out. This does not include Fairness or idle frames.")
_RprSpanStatsOutOamEchoFrames_Type = Counter64
_RprSpanStatsOutOamEchoFrames_Object = MibTableColumn
rprSpanStatsOutOamEchoFrames = _RprSpanStatsOutOamEchoFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 43),
    _RprSpanStatsOutOamEchoFrames_Type()
)
rprSpanStatsOutOamEchoFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamEchoFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamEchoFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromCtrlOamEchoFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamEchoFrames.setDescription("The number of transmitted (MAC to PHY) OAM echo frames generated by this MAC.")
_RprSpanStatsOutOamFlushFrames_Type = Counter64
_RprSpanStatsOutOamFlushFrames_Object = MibTableColumn
rprSpanStatsOutOamFlushFrames = _RprSpanStatsOutOamFlushFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 44),
    _RprSpanStatsOutOamFlushFrames_Type()
)
rprSpanStatsOutOamFlushFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamFlushFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamFlushFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromCtrlOamFlushFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamFlushFrames.setDescription("The number of transmitted (MAC to PHY) OAM flush frames generated by this MAC.")
_RprSpanStatsOutOamOrgFrames_Type = Counter64
_RprSpanStatsOutOamOrgFrames_Object = MibTableColumn
rprSpanStatsOutOamOrgFrames = _RprSpanStatsOutOamOrgFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 45),
    _RprSpanStatsOutOamOrgFrames_Type()
)
rprSpanStatsOutOamOrgFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamOrgFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamOrgFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromCtrlOamOrgFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutOamOrgFrames.setDescription("The number of transmitted (MAC to PHY) OAM Org frames generated by this MAC.")
_RprSpanStatsOutTopoAtdFrames_Type = Counter64
_RprSpanStatsOutTopoAtdFrames_Object = MibTableColumn
rprSpanStatsOutTopoAtdFrames = _RprSpanStatsOutTopoAtdFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 46),
    _RprSpanStatsOutTopoAtdFrames_Type()
)
rprSpanStatsOutTopoAtdFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoAtdFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoAtdFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromCtrlTopoATDFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoAtdFrames.setDescription("The number of transmitted (MAC to PHY) topology ATD frames generated by this MAC.")
_RprSpanStatsOutTopoChkSumFrames_Type = Counter64
_RprSpanStatsOutTopoChkSumFrames_Object = MibTableColumn
rprSpanStatsOutTopoChkSumFrames = _RprSpanStatsOutTopoChkSumFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 47),
    _RprSpanStatsOutTopoChkSumFrames_Type()
)
rprSpanStatsOutTopoChkSumFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoChkSumFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoChkSumFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromCtrlTopoSumFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoChkSumFrames.setDescription("The number of transmitted (MAC to PHY) topology checksum frames generated by this MAC.")
_RprSpanStatsOutTopoTpFrames_Type = Counter64
_RprSpanStatsOutTopoTpFrames_Object = MibTableColumn
rprSpanStatsOutTopoTpFrames = _RprSpanStatsOutTopoTpFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 3, 4, 1, 48),
    _RprSpanStatsOutTopoTpFrames_Type()
)
rprSpanStatsOutTopoTpFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoTpFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoTpFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromCtrlTopoTPFrames")
if mibBuilder.loadTexts:
    rprSpanStatsOutTopoTpFrames.setDescription("The number of transmitted (MAC to PHY) topology TP frames generated by this MAC.")
_RprClientCounters_ObjectIdentity = ObjectIdentity
rprClientCounters = _RprClientCounters_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 1, 4)
)
_RprClientCountersCurrentTable_Object = MibTable
rprClientCountersCurrentTable = _RprClientCountersCurrentTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    rprClientCountersCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCountersCurrentTable.setDescription("The local station traffic current counters table. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprClientCountersCurrentEntry_Object = MibTableRow
rprClientCountersCurrentEntry = _RprClientCountersCurrentEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1)
)
rprClientCountersCurrentEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprClientCurrentIfIndex"),
)
if mibBuilder.loadTexts:
    rprClientCountersCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCountersCurrentEntry.setDescription("Frames and octets statistics for the current interval for the local station traffic of a particular RPR client interface. The corresponding instance of rprIfTimeElapsed indicates the number of seconds which have elapsed so far in the current interval.")
_RprClientCurrentIfIndex_Type = InterfaceIndex
_RprClientCurrentIfIndex_Object = MibTableColumn
rprClientCurrentIfIndex = _RprClientCurrentIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 1),
    _RprClientCurrentIfIndex_Type()
)
rprClientCurrentIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprClientCurrentIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprClientCurrentIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprClientCurrentInUcastClassAFrames_Type = HCPerfCurrentCount
_RprClientCurrentInUcastClassAFrames_Object = MibTableColumn
rprClientCurrentInUcastClassAFrames = _RprClientCurrentInUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 2),
    _RprClientCurrentInUcastClassAFrames_Type()
)
rprClientCurrentInUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassAFrames.setDescription("The number of MAC to client classA unicast frames in the current interval.")
_RprClientCurrentInUcastClassAOctets_Type = HCPerfCurrentCount
_RprClientCurrentInUcastClassAOctets_Object = MibTableColumn
rprClientCurrentInUcastClassAOctets = _RprClientCurrentInUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 3),
    _RprClientCurrentInUcastClassAOctets_Type()
)
rprClientCurrentInUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassAOctets.setDescription("The number of MAC to client classA unicast octets in the current interval.")
_RprClientCurrentInUcastClassBCirFrames_Type = HCPerfCurrentCount
_RprClientCurrentInUcastClassBCirFrames_Object = MibTableColumn
rprClientCurrentInUcastClassBCirFrames = _RprClientCurrentInUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 4),
    _RprClientCurrentInUcastClassBCirFrames_Type()
)
rprClientCurrentInUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassBCirFrames.setDescription("The number of MAC to client classB CIR unicast frames in the current interval.")
_RprClientCurrentInUcastClassBCirOctets_Type = HCPerfCurrentCount
_RprClientCurrentInUcastClassBCirOctets_Object = MibTableColumn
rprClientCurrentInUcastClassBCirOctets = _RprClientCurrentInUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 5),
    _RprClientCurrentInUcastClassBCirOctets_Type()
)
rprClientCurrentInUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassBCirOctets.setDescription("The number of MAC to client classB CIR unicast octets in the current interval.")
_RprClientCurrentInUcastClassBEirFrames_Type = HCPerfCurrentCount
_RprClientCurrentInUcastClassBEirFrames_Object = MibTableColumn
rprClientCurrentInUcastClassBEirFrames = _RprClientCurrentInUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 6),
    _RprClientCurrentInUcastClassBEirFrames_Type()
)
rprClientCurrentInUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassBEirFrames.setDescription("The number of MAC to client classB EIR unicast frames in the current interval.")
_RprClientCurrentInUcastClassBEirOctets_Type = HCPerfCurrentCount
_RprClientCurrentInUcastClassBEirOctets_Object = MibTableColumn
rprClientCurrentInUcastClassBEirOctets = _RprClientCurrentInUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 7),
    _RprClientCurrentInUcastClassBEirOctets_Type()
)
rprClientCurrentInUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassBEirOctets.setDescription("The number of MAC to client classB EIR unicast octets in the current interval.")
_RprClientCurrentInUcastClassCFrames_Type = HCPerfCurrentCount
_RprClientCurrentInUcastClassCFrames_Object = MibTableColumn
rprClientCurrentInUcastClassCFrames = _RprClientCurrentInUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 8),
    _RprClientCurrentInUcastClassCFrames_Type()
)
rprClientCurrentInUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassCFrames.setDescription("The number of MAC to client classC unicast frames in the current interval.")
_RprClientCurrentInUcastClassCOctets_Type = HCPerfCurrentCount
_RprClientCurrentInUcastClassCOctets_Object = MibTableColumn
rprClientCurrentInUcastClassCOctets = _RprClientCurrentInUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 9),
    _RprClientCurrentInUcastClassCOctets_Type()
)
rprClientCurrentInUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInUcastClassCOctets.setDescription("The number of MAC to client classC unicast octets in the current interval.")
_RprClientCurrentInMcastClassAFrames_Type = HCPerfCurrentCount
_RprClientCurrentInMcastClassAFrames_Object = MibTableColumn
rprClientCurrentInMcastClassAFrames = _RprClientCurrentInMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 10),
    _RprClientCurrentInMcastClassAFrames_Type()
)
rprClientCurrentInMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassAFrames.setDescription("The number of MAC to client classA multicast and broadcast frames in the current interval.")
_RprClientCurrentInMcastClassAOctets_Type = HCPerfCurrentCount
_RprClientCurrentInMcastClassAOctets_Object = MibTableColumn
rprClientCurrentInMcastClassAOctets = _RprClientCurrentInMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 11),
    _RprClientCurrentInMcastClassAOctets_Type()
)
rprClientCurrentInMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassAOctets.setDescription("The number of MAC to client classA multicast and broadcast octets in the current interval.")
_RprClientCurrentInMcastClassBCirFrames_Type = HCPerfCurrentCount
_RprClientCurrentInMcastClassBCirFrames_Object = MibTableColumn
rprClientCurrentInMcastClassBCirFrames = _RprClientCurrentInMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 12),
    _RprClientCurrentInMcastClassBCirFrames_Type()
)
rprClientCurrentInMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassBCirFrames.setDescription("The number of MAC to client classB CIR multicast and broadcast frames in the current interval.")
_RprClientCurrentInMcastClassBCirOctets_Type = HCPerfCurrentCount
_RprClientCurrentInMcastClassBCirOctets_Object = MibTableColumn
rprClientCurrentInMcastClassBCirOctets = _RprClientCurrentInMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 13),
    _RprClientCurrentInMcastClassBCirOctets_Type()
)
rprClientCurrentInMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassBCirOctets.setDescription("The number of MAC to client classB CIR multicast and broadcast octets in the current interval.")
_RprClientCurrentInMcastClassBEirFrames_Type = HCPerfCurrentCount
_RprClientCurrentInMcastClassBEirFrames_Object = MibTableColumn
rprClientCurrentInMcastClassBEirFrames = _RprClientCurrentInMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 14),
    _RprClientCurrentInMcastClassBEirFrames_Type()
)
rprClientCurrentInMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassBEirFrames.setDescription("The number of MAC to client classB EIR multicast and broadcast frames in the current interval.")
_RprClientCurrentInMcastClassBEirOctets_Type = HCPerfCurrentCount
_RprClientCurrentInMcastClassBEirOctets_Object = MibTableColumn
rprClientCurrentInMcastClassBEirOctets = _RprClientCurrentInMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 15),
    _RprClientCurrentInMcastClassBEirOctets_Type()
)
rprClientCurrentInMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassBEirOctets.setDescription("The number of MAC to client classB EIR multicast and broadcast octets in the current interval.")
_RprClientCurrentInMcastClassCFrames_Type = HCPerfCurrentCount
_RprClientCurrentInMcastClassCFrames_Object = MibTableColumn
rprClientCurrentInMcastClassCFrames = _RprClientCurrentInMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 16),
    _RprClientCurrentInMcastClassCFrames_Type()
)
rprClientCurrentInMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassCFrames.setDescription("The number of MAC to client classC multicast and broadcast frames in the current interval.")
_RprClientCurrentInMcastClassCOctets_Type = HCPerfCurrentCount
_RprClientCurrentInMcastClassCOctets_Object = MibTableColumn
rprClientCurrentInMcastClassCOctets = _RprClientCurrentInMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 17),
    _RprClientCurrentInMcastClassCOctets_Type()
)
rprClientCurrentInMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentInMcastClassCOctets.setDescription("The number of MAC to client classC multicast and broadcast octets in the current interval.")
_RprClientCurrentOutUcastClassAFrames_Type = HCPerfCurrentCount
_RprClientCurrentOutUcastClassAFrames_Object = MibTableColumn
rprClientCurrentOutUcastClassAFrames = _RprClientCurrentOutUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 18),
    _RprClientCurrentOutUcastClassAFrames_Type()
)
rprClientCurrentOutUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassAFrames.setDescription("The number of client to MAC classA unicast frames in the current interval.")
_RprClientCurrentOutUcastClassAOctets_Type = HCPerfCurrentCount
_RprClientCurrentOutUcastClassAOctets_Object = MibTableColumn
rprClientCurrentOutUcastClassAOctets = _RprClientCurrentOutUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 19),
    _RprClientCurrentOutUcastClassAOctets_Type()
)
rprClientCurrentOutUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassAOctets.setDescription("The number of client to MAC classA unicast octets in the current interval.")
_RprClientCurrentOutUcastClassBCirFrames_Type = HCPerfCurrentCount
_RprClientCurrentOutUcastClassBCirFrames_Object = MibTableColumn
rprClientCurrentOutUcastClassBCirFrames = _RprClientCurrentOutUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 20),
    _RprClientCurrentOutUcastClassBCirFrames_Type()
)
rprClientCurrentOutUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassBCirFrames.setDescription("The number of client to MAC classB CIR unicast frames in the current interval.")
_RprClientCurrentOutUcastClassBCirOctets_Type = HCPerfCurrentCount
_RprClientCurrentOutUcastClassBCirOctets_Object = MibTableColumn
rprClientCurrentOutUcastClassBCirOctets = _RprClientCurrentOutUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 21),
    _RprClientCurrentOutUcastClassBCirOctets_Type()
)
rprClientCurrentOutUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassBCirOctets.setDescription("The number of client to MAC classB CIR unicast octets in the current interval.")
_RprClientCurrentOutUcastClassBEirFrames_Type = HCPerfCurrentCount
_RprClientCurrentOutUcastClassBEirFrames_Object = MibTableColumn
rprClientCurrentOutUcastClassBEirFrames = _RprClientCurrentOutUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 22),
    _RprClientCurrentOutUcastClassBEirFrames_Type()
)
rprClientCurrentOutUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassBEirFrames.setDescription("The number of client to MAC classB EIR unicast frames in the current interval.")
_RprClientCurrentOutUcastClassBEirOctets_Type = HCPerfCurrentCount
_RprClientCurrentOutUcastClassBEirOctets_Object = MibTableColumn
rprClientCurrentOutUcastClassBEirOctets = _RprClientCurrentOutUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 23),
    _RprClientCurrentOutUcastClassBEirOctets_Type()
)
rprClientCurrentOutUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassBEirOctets.setDescription("The number of client to MAC classB EIR unicast octets in the current interval.")
_RprClientCurrentOutUcastClassCFrames_Type = HCPerfCurrentCount
_RprClientCurrentOutUcastClassCFrames_Object = MibTableColumn
rprClientCurrentOutUcastClassCFrames = _RprClientCurrentOutUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 24),
    _RprClientCurrentOutUcastClassCFrames_Type()
)
rprClientCurrentOutUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassCFrames.setDescription("The number of client to MAC classC unicast frames in the current interval.")
_RprClientCurrentOutUcastClassCOctets_Type = HCPerfCurrentCount
_RprClientCurrentOutUcastClassCOctets_Object = MibTableColumn
rprClientCurrentOutUcastClassCOctets = _RprClientCurrentOutUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 25),
    _RprClientCurrentOutUcastClassCOctets_Type()
)
rprClientCurrentOutUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutUcastClassCOctets.setDescription("The number of client to MAC classC unicast octets in the current interval.")
_RprClientCurrentOutMcastClassAFrames_Type = HCPerfCurrentCount
_RprClientCurrentOutMcastClassAFrames_Object = MibTableColumn
rprClientCurrentOutMcastClassAFrames = _RprClientCurrentOutMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 26),
    _RprClientCurrentOutMcastClassAFrames_Type()
)
rprClientCurrentOutMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassAFrames.setDescription("The number of client to MAC classA multicast and broadcast frames in the current interval.")
_RprClientCurrentOutMcastClassAOctets_Type = HCPerfCurrentCount
_RprClientCurrentOutMcastClassAOctets_Object = MibTableColumn
rprClientCurrentOutMcastClassAOctets = _RprClientCurrentOutMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 27),
    _RprClientCurrentOutMcastClassAOctets_Type()
)
rprClientCurrentOutMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassAOctets.setDescription("The number of client to MAC classA multicast and broadcast octets in the current interval.")
_RprClientCurrentOutMcastClassBCirFrames_Type = HCPerfCurrentCount
_RprClientCurrentOutMcastClassBCirFrames_Object = MibTableColumn
rprClientCurrentOutMcastClassBCirFrames = _RprClientCurrentOutMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 28),
    _RprClientCurrentOutMcastClassBCirFrames_Type()
)
rprClientCurrentOutMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassBCirFrames.setDescription("The number of client to MAC classB CIR multicast and broadcast frames in the current interval.")
_RprClientCurrentOutMcastClassBCirOctets_Type = HCPerfCurrentCount
_RprClientCurrentOutMcastClassBCirOctets_Object = MibTableColumn
rprClientCurrentOutMcastClassBCirOctets = _RprClientCurrentOutMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 29),
    _RprClientCurrentOutMcastClassBCirOctets_Type()
)
rprClientCurrentOutMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassBCirOctets.setDescription("The number of client to MAC classB CIR multicast and broadcast octets in the current interval.")
_RprClientCurrentOutMcastClassBEirFrames_Type = HCPerfCurrentCount
_RprClientCurrentOutMcastClassBEirFrames_Object = MibTableColumn
rprClientCurrentOutMcastClassBEirFrames = _RprClientCurrentOutMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 30),
    _RprClientCurrentOutMcastClassBEirFrames_Type()
)
rprClientCurrentOutMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassBEirFrames.setDescription("The number of client to MAC classB EIR multicast and broadcast frames in the current interval.")
_RprClientCurrentOutMcastClassBEirOctets_Type = HCPerfCurrentCount
_RprClientCurrentOutMcastClassBEirOctets_Object = MibTableColumn
rprClientCurrentOutMcastClassBEirOctets = _RprClientCurrentOutMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 31),
    _RprClientCurrentOutMcastClassBEirOctets_Type()
)
rprClientCurrentOutMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassBEirOctets.setDescription("The number of client to MAC classB EIR multicast and broadcast octets in the current interval.")
_RprClientCurrentOutMcastClassCFrames_Type = HCPerfCurrentCount
_RprClientCurrentOutMcastClassCFrames_Object = MibTableColumn
rprClientCurrentOutMcastClassCFrames = _RprClientCurrentOutMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 32),
    _RprClientCurrentOutMcastClassCFrames_Type()
)
rprClientCurrentOutMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassCFrames.setDescription("The number of client to MAC classC multicast and broadcast frames in the current interval.")
_RprClientCurrentOutMcastClassCOctets_Type = HCPerfCurrentCount
_RprClientCurrentOutMcastClassCOctets_Object = MibTableColumn
rprClientCurrentOutMcastClassCOctets = _RprClientCurrentOutMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 1, 1, 33),
    _RprClientCurrentOutMcastClassCOctets_Type()
)
rprClientCurrentOutMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentOutMcastClassCOctets.setDescription("The number of client to MAC classC multicast and broadcast octets in the current interval.")
_RprClientCountersIntervalTable_Object = MibTable
rprClientCountersIntervalTable = _RprClientCountersIntervalTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2)
)
if mibBuilder.loadTexts:
    rprClientCountersIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCountersIntervalTable.setDescription("The local station traffic interval counters table. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprClientCountersIntervalEntry_Object = MibTableRow
rprClientCountersIntervalEntry = _RprClientCountersIntervalEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1)
)
rprClientCountersIntervalEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprClientIntervalIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprClientIntervalNumber"),
)
if mibBuilder.loadTexts:
    rprClientCountersIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCountersIntervalEntry.setDescription("Frames and octets statistics collected for a particular interval for local station traffic of a particular RPR interface. The corresponding instance of rprIfValidIntervals indicates the number of intervals for which the set of statistics is available.")
_RprClientIntervalIfIndex_Type = InterfaceIndex
_RprClientIntervalIfIndex_Object = MibTableColumn
rprClientIntervalIfIndex = _RprClientIntervalIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 1),
    _RprClientIntervalIfIndex_Type()
)
rprClientIntervalIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprClientIntervalIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalIfIndex.setDescription("The ifIndex of this RPR interface.")


class _RprClientIntervalNumber_Type(Unsigned32):
    """Custom type rprClientIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_RprClientIntervalNumber_Type.__name__ = "Unsigned32"
_RprClientIntervalNumber_Object = MibTableColumn
rprClientIntervalNumber = _RprClientIntervalNumber_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 2),
    _RprClientIntervalNumber_Type()
)
rprClientIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprClientIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and interval identified by N is the interval immediately preceding the one identified by N-1.")
_RprClientIntervalValidData_Type = TruthValue
_RprClientIntervalValidData_Object = MibTableColumn
rprClientIntervalValidData = _RprClientIntervalValidData_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 3),
    _RprClientIntervalValidData_Type()
)
rprClientIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalValidData.setDescription("This variable indicates if the data for this interval is valid. It will be valid if it contains data for 900 seconds plus or minus 10 seconds.")


class _RprClientIntervalTimeElapsed_Type(Unsigned32):
    """Custom type rprClientIntervalTimeElapsed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_RprClientIntervalTimeElapsed_Type.__name__ = "Unsigned32"
_RprClientIntervalTimeElapsed_Object = MibTableColumn
rprClientIntervalTimeElapsed = _RprClientIntervalTimeElapsed_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 4),
    _RprClientIntervalTimeElapsed_Type()
)
rprClientIntervalTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalTimeElapsed.setUnits("Seconds")
if mibBuilder.loadTexts:
    rprClientIntervalTimeElapsed.setDescription("The duration of a particular interval in seconds. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")
_RprClientIntervalInUcastClassAFrames_Type = HCPerfIntervalCount
_RprClientIntervalInUcastClassAFrames_Object = MibTableColumn
rprClientIntervalInUcastClassAFrames = _RprClientIntervalInUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 5),
    _RprClientIntervalInUcastClassAFrames_Type()
)
rprClientIntervalInUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassAFrames.setDescription("The number of MAC to client classA unicast frames in a particular interval in the past 24 hours.")
_RprClientIntervalInUcastClassAOctets_Type = HCPerfIntervalCount
_RprClientIntervalInUcastClassAOctets_Object = MibTableColumn
rprClientIntervalInUcastClassAOctets = _RprClientIntervalInUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 6),
    _RprClientIntervalInUcastClassAOctets_Type()
)
rprClientIntervalInUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassAOctets.setDescription("The number of MAC to client classA unicast octets in a particular interval in the past 24 hours.")
_RprClientIntervalInUcastClassBCirFrames_Type = HCPerfIntervalCount
_RprClientIntervalInUcastClassBCirFrames_Object = MibTableColumn
rprClientIntervalInUcastClassBCirFrames = _RprClientIntervalInUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 7),
    _RprClientIntervalInUcastClassBCirFrames_Type()
)
rprClientIntervalInUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassBCirFrames.setDescription("The number of MAC to client classB CIR unicast frames in a particular interval in the past 24 hours.")
_RprClientIntervalInUcastClassBCirOctets_Type = HCPerfIntervalCount
_RprClientIntervalInUcastClassBCirOctets_Object = MibTableColumn
rprClientIntervalInUcastClassBCirOctets = _RprClientIntervalInUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 8),
    _RprClientIntervalInUcastClassBCirOctets_Type()
)
rprClientIntervalInUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassBCirOctets.setDescription("The number of MAC to client classB CIR unicast octets in a particular interval in the past 24 hours.")
_RprClientIntervalInUcastClassBEirFrames_Type = HCPerfIntervalCount
_RprClientIntervalInUcastClassBEirFrames_Object = MibTableColumn
rprClientIntervalInUcastClassBEirFrames = _RprClientIntervalInUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 9),
    _RprClientIntervalInUcastClassBEirFrames_Type()
)
rprClientIntervalInUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassBEirFrames.setDescription("The number of MAC to client classB EIR unicast frames in a particular interval in the past 24 hours.")
_RprClientIntervalInUcastClassBEirOctets_Type = HCPerfIntervalCount
_RprClientIntervalInUcastClassBEirOctets_Object = MibTableColumn
rprClientIntervalInUcastClassBEirOctets = _RprClientIntervalInUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 10),
    _RprClientIntervalInUcastClassBEirOctets_Type()
)
rprClientIntervalInUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassBEirOctets.setDescription("The number of MAC to client classB EIR unicast octets in a particular interval in the past 24 hours.")
_RprClientIntervalInUcastClassCFrames_Type = HCPerfIntervalCount
_RprClientIntervalInUcastClassCFrames_Object = MibTableColumn
rprClientIntervalInUcastClassCFrames = _RprClientIntervalInUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 11),
    _RprClientIntervalInUcastClassCFrames_Type()
)
rprClientIntervalInUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassCFrames.setDescription("The number of MAC to client classC unicast frames in a particular interval in the past 24 hours.")
_RprClientIntervalInUcastClassCOctets_Type = HCPerfIntervalCount
_RprClientIntervalInUcastClassCOctets_Object = MibTableColumn
rprClientIntervalInUcastClassCOctets = _RprClientIntervalInUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 12),
    _RprClientIntervalInUcastClassCOctets_Type()
)
rprClientIntervalInUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInUcastClassCOctets.setDescription("The number of MAC to client classC unicast octets in a particular interval in the past 24 hours.")
_RprClientIntervalInMcastClassAFrames_Type = HCPerfIntervalCount
_RprClientIntervalInMcastClassAFrames_Object = MibTableColumn
rprClientIntervalInMcastClassAFrames = _RprClientIntervalInMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 13),
    _RprClientIntervalInMcastClassAFrames_Type()
)
rprClientIntervalInMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassAFrames.setDescription("The number of MAC to client classA multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprClientIntervalInMcastClassAOctets_Type = HCPerfIntervalCount
_RprClientIntervalInMcastClassAOctets_Object = MibTableColumn
rprClientIntervalInMcastClassAOctets = _RprClientIntervalInMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 14),
    _RprClientIntervalInMcastClassAOctets_Type()
)
rprClientIntervalInMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassAOctets.setDescription("The number of MAC to client classA multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprClientIntervalInMcastClassBCirFrames_Type = HCPerfIntervalCount
_RprClientIntervalInMcastClassBCirFrames_Object = MibTableColumn
rprClientIntervalInMcastClassBCirFrames = _RprClientIntervalInMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 15),
    _RprClientIntervalInMcastClassBCirFrames_Type()
)
rprClientIntervalInMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassBCirFrames.setDescription("The number of MAC to client classB CIR multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprClientIntervalInMcastClassBCirOctets_Type = HCPerfIntervalCount
_RprClientIntervalInMcastClassBCirOctets_Object = MibTableColumn
rprClientIntervalInMcastClassBCirOctets = _RprClientIntervalInMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 16),
    _RprClientIntervalInMcastClassBCirOctets_Type()
)
rprClientIntervalInMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassBCirOctets.setDescription("The number of MAC to client classB CIR multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprClientIntervalInMcastClassBEirFrames_Type = HCPerfIntervalCount
_RprClientIntervalInMcastClassBEirFrames_Object = MibTableColumn
rprClientIntervalInMcastClassBEirFrames = _RprClientIntervalInMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 17),
    _RprClientIntervalInMcastClassBEirFrames_Type()
)
rprClientIntervalInMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassBEirFrames.setDescription("The number of MAC to client classB EIR multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprClientIntervalInMcastClassBEirOctets_Type = HCPerfIntervalCount
_RprClientIntervalInMcastClassBEirOctets_Object = MibTableColumn
rprClientIntervalInMcastClassBEirOctets = _RprClientIntervalInMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 18),
    _RprClientIntervalInMcastClassBEirOctets_Type()
)
rprClientIntervalInMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassBEirOctets.setDescription("The number of MAC to client classB EIR multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprClientIntervalInMcastClassCFrames_Type = HCPerfIntervalCount
_RprClientIntervalInMcastClassCFrames_Object = MibTableColumn
rprClientIntervalInMcastClassCFrames = _RprClientIntervalInMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 19),
    _RprClientIntervalInMcastClassCFrames_Type()
)
rprClientIntervalInMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassCFrames.setDescription("The number of MAC to client classC multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprClientIntervalInMcastClassCOctets_Type = HCPerfIntervalCount
_RprClientIntervalInMcastClassCOctets_Object = MibTableColumn
rprClientIntervalInMcastClassCOctets = _RprClientIntervalInMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 20),
    _RprClientIntervalInMcastClassCOctets_Type()
)
rprClientIntervalInMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalInMcastClassCOctets.setDescription("The number of MAC to client classC multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprClientIntervalOutUcastClassAFrames_Type = HCPerfIntervalCount
_RprClientIntervalOutUcastClassAFrames_Object = MibTableColumn
rprClientIntervalOutUcastClassAFrames = _RprClientIntervalOutUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 21),
    _RprClientIntervalOutUcastClassAFrames_Type()
)
rprClientIntervalOutUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassAFrames.setDescription("The number of client to MAC classA unicast frames in a particular interval in the past 24 hours.")
_RprClientIntervalOutUcastClassAOctets_Type = HCPerfIntervalCount
_RprClientIntervalOutUcastClassAOctets_Object = MibTableColumn
rprClientIntervalOutUcastClassAOctets = _RprClientIntervalOutUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 22),
    _RprClientIntervalOutUcastClassAOctets_Type()
)
rprClientIntervalOutUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassAOctets.setDescription("The number of client to MAC classA unicast octets in a particular interval in the past 24 hours.")
_RprClientIntervalOutUcastClassBCirFrames_Type = HCPerfIntervalCount
_RprClientIntervalOutUcastClassBCirFrames_Object = MibTableColumn
rprClientIntervalOutUcastClassBCirFrames = _RprClientIntervalOutUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 23),
    _RprClientIntervalOutUcastClassBCirFrames_Type()
)
rprClientIntervalOutUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassBCirFrames.setDescription("The number of client to MAC classB CIR unicast frames in a particular interval in the past 24 hours.")
_RprClientIntervalOutUcastClassBCirOctets_Type = HCPerfIntervalCount
_RprClientIntervalOutUcastClassBCirOctets_Object = MibTableColumn
rprClientIntervalOutUcastClassBCirOctets = _RprClientIntervalOutUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 24),
    _RprClientIntervalOutUcastClassBCirOctets_Type()
)
rprClientIntervalOutUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassBCirOctets.setDescription("The number of client to MAC classB CIR unicast octets in a particular interval in the past 24 hours.")
_RprClientIntervalOutUcastClassBEirFrames_Type = HCPerfIntervalCount
_RprClientIntervalOutUcastClassBEirFrames_Object = MibTableColumn
rprClientIntervalOutUcastClassBEirFrames = _RprClientIntervalOutUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 25),
    _RprClientIntervalOutUcastClassBEirFrames_Type()
)
rprClientIntervalOutUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassBEirFrames.setDescription("The number of client to MAC classB EIR unicast frames in a particular interval in the past 24 hours.")
_RprClientIntervalOutUcastClassBEirOctets_Type = HCPerfIntervalCount
_RprClientIntervalOutUcastClassBEirOctets_Object = MibTableColumn
rprClientIntervalOutUcastClassBEirOctets = _RprClientIntervalOutUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 26),
    _RprClientIntervalOutUcastClassBEirOctets_Type()
)
rprClientIntervalOutUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassBEirOctets.setDescription("The number of client to MAC classB EIR unicast octets in a particular interval in the past 24 hours.")
_RprClientIntervalOutUcastClassCFrames_Type = HCPerfIntervalCount
_RprClientIntervalOutUcastClassCFrames_Object = MibTableColumn
rprClientIntervalOutUcastClassCFrames = _RprClientIntervalOutUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 27),
    _RprClientIntervalOutUcastClassCFrames_Type()
)
rprClientIntervalOutUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassCFrames.setDescription("The number of client to MAC classC unicast frames in a particular interval in the past 24 hours.")
_RprClientIntervalOutUcastClassCOctets_Type = HCPerfIntervalCount
_RprClientIntervalOutUcastClassCOctets_Object = MibTableColumn
rprClientIntervalOutUcastClassCOctets = _RprClientIntervalOutUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 28),
    _RprClientIntervalOutUcastClassCOctets_Type()
)
rprClientIntervalOutUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutUcastClassCOctets.setDescription("The number of client to MAC classC unicast octets in a particular interval in the past 24 hours.")
_RprClientIntervalOutMcastClassAFrames_Type = HCPerfIntervalCount
_RprClientIntervalOutMcastClassAFrames_Object = MibTableColumn
rprClientIntervalOutMcastClassAFrames = _RprClientIntervalOutMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 29),
    _RprClientIntervalOutMcastClassAFrames_Type()
)
rprClientIntervalOutMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassAFrames.setDescription("The number of client to MAC classA multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprClientIntervalOutMcastClassAOctets_Type = HCPerfIntervalCount
_RprClientIntervalOutMcastClassAOctets_Object = MibTableColumn
rprClientIntervalOutMcastClassAOctets = _RprClientIntervalOutMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 30),
    _RprClientIntervalOutMcastClassAOctets_Type()
)
rprClientIntervalOutMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassAOctets.setDescription("The number of client to MAC classA multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprClientIntervalOutMcastClassBCirFrames_Type = HCPerfIntervalCount
_RprClientIntervalOutMcastClassBCirFrames_Object = MibTableColumn
rprClientIntervalOutMcastClassBCirFrames = _RprClientIntervalOutMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 31),
    _RprClientIntervalOutMcastClassBCirFrames_Type()
)
rprClientIntervalOutMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassBCirFrames.setDescription("The number of client to MAC classB CIR multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprClientIntervalOutMcastClassBCirOctets_Type = HCPerfIntervalCount
_RprClientIntervalOutMcastClassBCirOctets_Object = MibTableColumn
rprClientIntervalOutMcastClassBCirOctets = _RprClientIntervalOutMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 32),
    _RprClientIntervalOutMcastClassBCirOctets_Type()
)
rprClientIntervalOutMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassBCirOctets.setDescription("The number of client to MAC classB CIR multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprClientIntervalOutMcastClassBEirFrames_Type = HCPerfIntervalCount
_RprClientIntervalOutMcastClassBEirFrames_Object = MibTableColumn
rprClientIntervalOutMcastClassBEirFrames = _RprClientIntervalOutMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 33),
    _RprClientIntervalOutMcastClassBEirFrames_Type()
)
rprClientIntervalOutMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassBEirFrames.setDescription("The number of client to MAC classB EIR multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprClientIntervalOutMcastClassBEirOctets_Type = HCPerfIntervalCount
_RprClientIntervalOutMcastClassBEirOctets_Object = MibTableColumn
rprClientIntervalOutMcastClassBEirOctets = _RprClientIntervalOutMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 34),
    _RprClientIntervalOutMcastClassBEirOctets_Type()
)
rprClientIntervalOutMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassBEirOctets.setDescription("The number of client to MAC classB EIR multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprClientIntervalOutMcastClassCFrames_Type = HCPerfIntervalCount
_RprClientIntervalOutMcastClassCFrames_Object = MibTableColumn
rprClientIntervalOutMcastClassCFrames = _RprClientIntervalOutMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 35),
    _RprClientIntervalOutMcastClassCFrames_Type()
)
rprClientIntervalOutMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassCFrames.setDescription("The number of client to MAC classC multicast and broadcast frames in a particular interval in the past 24 hours.")
_RprClientIntervalOutMcastClassCOctets_Type = HCPerfIntervalCount
_RprClientIntervalOutMcastClassCOctets_Object = MibTableColumn
rprClientIntervalOutMcastClassCOctets = _RprClientIntervalOutMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 2, 1, 36),
    _RprClientIntervalOutMcastClassCOctets_Type()
)
rprClientIntervalOutMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalOutMcastClassCOctets.setDescription("The number of client to MAC classC multicast and broadcast octets in a particular interval in the past 24 hours.")
_RprClientCountersDayTable_Object = MibTable
rprClientCountersDayTable = _RprClientCountersDayTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3)
)
if mibBuilder.loadTexts:
    rprClientCountersDayTable.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCountersDayTable.setDescription("The RPR Mac Client Day Table contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprClientCountersDayEntry_Object = MibTableRow
rprClientCountersDayEntry = _RprClientCountersDayEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1)
)
rprClientCountersDayEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprClientDayIfIndex"),
)
if mibBuilder.loadTexts:
    rprClientCountersDayEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCountersDayEntry.setDescription("An entry in the RPR Client Day table.")
_RprClientDayIfIndex_Type = InterfaceIndex
_RprClientDayIfIndex_Object = MibTableColumn
rprClientDayIfIndex = _RprClientDayIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 1),
    _RprClientDayIfIndex_Type()
)
rprClientDayIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprClientDayIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprClientDayInUcastClassAFrames_Type = HCPerfTotalCount
_RprClientDayInUcastClassAFrames_Object = MibTableColumn
rprClientDayInUcastClassAFrames = _RprClientDayInUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 2),
    _RprClientDayInUcastClassAFrames_Type()
)
rprClientDayInUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassAFrames.setDescription("The number of MAC to client classA unicast frames.")
_RprClientDayInUcastClassAOctets_Type = HCPerfTotalCount
_RprClientDayInUcastClassAOctets_Object = MibTableColumn
rprClientDayInUcastClassAOctets = _RprClientDayInUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 3),
    _RprClientDayInUcastClassAOctets_Type()
)
rprClientDayInUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassAOctets.setDescription("The number of MAC to client classA unicast octets.")
_RprClientDayInUcastClassBCirFrames_Type = HCPerfTotalCount
_RprClientDayInUcastClassBCirFrames_Object = MibTableColumn
rprClientDayInUcastClassBCirFrames = _RprClientDayInUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 4),
    _RprClientDayInUcastClassBCirFrames_Type()
)
rprClientDayInUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassBCirFrames.setDescription("The number of MAC to client classB CIR unicast frames.")
_RprClientDayInUcastClassBCirOctets_Type = HCPerfTotalCount
_RprClientDayInUcastClassBCirOctets_Object = MibTableColumn
rprClientDayInUcastClassBCirOctets = _RprClientDayInUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 5),
    _RprClientDayInUcastClassBCirOctets_Type()
)
rprClientDayInUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassBCirOctets.setDescription("The number of MAC to client classB CIR unicast octets.")
_RprClientDayInUcastClassBEirFrames_Type = HCPerfTotalCount
_RprClientDayInUcastClassBEirFrames_Object = MibTableColumn
rprClientDayInUcastClassBEirFrames = _RprClientDayInUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 6),
    _RprClientDayInUcastClassBEirFrames_Type()
)
rprClientDayInUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassBEirFrames.setDescription("The number of MAC to client classB EIR unicast frames.")
_RprClientDayInUcastClassBEirOctets_Type = HCPerfTotalCount
_RprClientDayInUcastClassBEirOctets_Object = MibTableColumn
rprClientDayInUcastClassBEirOctets = _RprClientDayInUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 7),
    _RprClientDayInUcastClassBEirOctets_Type()
)
rprClientDayInUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassBEirOctets.setDescription("The number of MAC to client classB EIR unicast octets.")
_RprClientDayInUcastClassCFrames_Type = HCPerfTotalCount
_RprClientDayInUcastClassCFrames_Object = MibTableColumn
rprClientDayInUcastClassCFrames = _RprClientDayInUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 8),
    _RprClientDayInUcastClassCFrames_Type()
)
rprClientDayInUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassCFrames.setDescription("The number of MAC to client classC unicast frames.")
_RprClientDayInUcastClassCOctets_Type = HCPerfTotalCount
_RprClientDayInUcastClassCOctets_Object = MibTableColumn
rprClientDayInUcastClassCOctets = _RprClientDayInUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 9),
    _RprClientDayInUcastClassCOctets_Type()
)
rprClientDayInUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInUcastClassCOctets.setDescription("The number of MAC to client classC unicast octets.")
_RprClientDayInMcastClassAFrames_Type = HCPerfTotalCount
_RprClientDayInMcastClassAFrames_Object = MibTableColumn
rprClientDayInMcastClassAFrames = _RprClientDayInMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 10),
    _RprClientDayInMcastClassAFrames_Type()
)
rprClientDayInMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassAFrames.setDescription("The number of MAC to client classA multicast and broadcast frames")
_RprClientDayInMcastClassAOctets_Type = HCPerfTotalCount
_RprClientDayInMcastClassAOctets_Object = MibTableColumn
rprClientDayInMcastClassAOctets = _RprClientDayInMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 11),
    _RprClientDayInMcastClassAOctets_Type()
)
rprClientDayInMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassAOctets.setDescription("The number of MAC to client classA multicast and broadcast octets")
_RprClientDayInMcastClassBCirFrames_Type = HCPerfTotalCount
_RprClientDayInMcastClassBCirFrames_Object = MibTableColumn
rprClientDayInMcastClassBCirFrames = _RprClientDayInMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 12),
    _RprClientDayInMcastClassBCirFrames_Type()
)
rprClientDayInMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassBCirFrames.setDescription("The number of MAC to client classB CIR multicast and broadcast frames")
_RprClientDayInMcastClassBCirOctets_Type = HCPerfTotalCount
_RprClientDayInMcastClassBCirOctets_Object = MibTableColumn
rprClientDayInMcastClassBCirOctets = _RprClientDayInMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 13),
    _RprClientDayInMcastClassBCirOctets_Type()
)
rprClientDayInMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassBCirOctets.setDescription("The number of MAC to client classB CIR multicast and broadcast octets")
_RprClientDayInMcastClassBEirFrames_Type = HCPerfTotalCount
_RprClientDayInMcastClassBEirFrames_Object = MibTableColumn
rprClientDayInMcastClassBEirFrames = _RprClientDayInMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 14),
    _RprClientDayInMcastClassBEirFrames_Type()
)
rprClientDayInMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassBEirFrames.setDescription("The number of MAC to client classB EIR multicast and broadcast frames")
_RprClientDayInMcastClassBEirOctets_Type = HCPerfTotalCount
_RprClientDayInMcastClassBEirOctets_Object = MibTableColumn
rprClientDayInMcastClassBEirOctets = _RprClientDayInMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 15),
    _RprClientDayInMcastClassBEirOctets_Type()
)
rprClientDayInMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassBEirOctets.setDescription("The number of MAC to client classB EIR multicast and broadcast octets")
_RprClientDayInMcastClassCFrames_Type = HCPerfTotalCount
_RprClientDayInMcastClassCFrames_Object = MibTableColumn
rprClientDayInMcastClassCFrames = _RprClientDayInMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 16),
    _RprClientDayInMcastClassCFrames_Type()
)
rprClientDayInMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassCFrames.setDescription("The number of MAC to client classC multicast and broadcast frames")
_RprClientDayInMcastClassCOctets_Type = HCPerfTotalCount
_RprClientDayInMcastClassCOctets_Object = MibTableColumn
rprClientDayInMcastClassCOctets = _RprClientDayInMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 17),
    _RprClientDayInMcastClassCOctets_Type()
)
rprClientDayInMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayInMcastClassCOctets.setDescription("The number of MAC to client classC multicast and broadcast octets")
_RprClientDayOutUcastClassAFrames_Type = HCPerfTotalCount
_RprClientDayOutUcastClassAFrames_Object = MibTableColumn
rprClientDayOutUcastClassAFrames = _RprClientDayOutUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 18),
    _RprClientDayOutUcastClassAFrames_Type()
)
rprClientDayOutUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassAFrames.setDescription("The number of client to MAC classA unicast frames.")
_RprClientDayOutUcastClassAOctets_Type = HCPerfTotalCount
_RprClientDayOutUcastClassAOctets_Object = MibTableColumn
rprClientDayOutUcastClassAOctets = _RprClientDayOutUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 19),
    _RprClientDayOutUcastClassAOctets_Type()
)
rprClientDayOutUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassAOctets.setDescription("The number of client to MAC classA unicast octets.")
_RprClientDayOutUcastClassBCirFrames_Type = HCPerfTotalCount
_RprClientDayOutUcastClassBCirFrames_Object = MibTableColumn
rprClientDayOutUcastClassBCirFrames = _RprClientDayOutUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 20),
    _RprClientDayOutUcastClassBCirFrames_Type()
)
rprClientDayOutUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassBCirFrames.setDescription("The number of client to MAC classB CIR unicast frames.")
_RprClientDayOutUcastClassBCirOctets_Type = HCPerfTotalCount
_RprClientDayOutUcastClassBCirOctets_Object = MibTableColumn
rprClientDayOutUcastClassBCirOctets = _RprClientDayOutUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 21),
    _RprClientDayOutUcastClassBCirOctets_Type()
)
rprClientDayOutUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassBCirOctets.setDescription("The number of client to MAC classB CIR unicast octets.")
_RprClientDayOutUcastClassBEirFrames_Type = HCPerfTotalCount
_RprClientDayOutUcastClassBEirFrames_Object = MibTableColumn
rprClientDayOutUcastClassBEirFrames = _RprClientDayOutUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 22),
    _RprClientDayOutUcastClassBEirFrames_Type()
)
rprClientDayOutUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassBEirFrames.setDescription("The number of client to MAC classB EIR unicast frames")
_RprClientDayOutUcastClassBEirOctets_Type = HCPerfTotalCount
_RprClientDayOutUcastClassBEirOctets_Object = MibTableColumn
rprClientDayOutUcastClassBEirOctets = _RprClientDayOutUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 23),
    _RprClientDayOutUcastClassBEirOctets_Type()
)
rprClientDayOutUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassBEirOctets.setDescription("The number of client to MAC classB EIR unicast octets")
_RprClientDayOutUcastClassCFrames_Type = HCPerfTotalCount
_RprClientDayOutUcastClassCFrames_Object = MibTableColumn
rprClientDayOutUcastClassCFrames = _RprClientDayOutUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 24),
    _RprClientDayOutUcastClassCFrames_Type()
)
rprClientDayOutUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassCFrames.setDescription("The number of client to MAC classC unicast frames")
_RprClientDayOutUcastClassCOctets_Type = HCPerfTotalCount
_RprClientDayOutUcastClassCOctets_Object = MibTableColumn
rprClientDayOutUcastClassCOctets = _RprClientDayOutUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 25),
    _RprClientDayOutUcastClassCOctets_Type()
)
rprClientDayOutUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutUcastClassCOctets.setDescription("The number of client to MAC classC unicast octets")
_RprClientDayOutMcastClassAFrames_Type = HCPerfTotalCount
_RprClientDayOutMcastClassAFrames_Object = MibTableColumn
rprClientDayOutMcastClassAFrames = _RprClientDayOutMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 26),
    _RprClientDayOutMcastClassAFrames_Type()
)
rprClientDayOutMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassAFrames.setDescription("The number of client to MAC classA multicast and broadcast frames.")
_RprClientDayOutMcastClassAOctets_Type = HCPerfTotalCount
_RprClientDayOutMcastClassAOctets_Object = MibTableColumn
rprClientDayOutMcastClassAOctets = _RprClientDayOutMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 27),
    _RprClientDayOutMcastClassAOctets_Type()
)
rprClientDayOutMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassAOctets.setDescription("The number of client to MAC classA multicast and broadcast octets.")
_RprClientDayOutMcastClassBCirFrames_Type = HCPerfTotalCount
_RprClientDayOutMcastClassBCirFrames_Object = MibTableColumn
rprClientDayOutMcastClassBCirFrames = _RprClientDayOutMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 28),
    _RprClientDayOutMcastClassBCirFrames_Type()
)
rprClientDayOutMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassBCirFrames.setDescription("The number of client to MAC classB CIR multicast and broadcast frames.")
_RprClientDayOutMcastClassBCirOctets_Type = HCPerfTotalCount
_RprClientDayOutMcastClassBCirOctets_Object = MibTableColumn
rprClientDayOutMcastClassBCirOctets = _RprClientDayOutMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 29),
    _RprClientDayOutMcastClassBCirOctets_Type()
)
rprClientDayOutMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassBCirOctets.setDescription("The number of client to MAC classB CIR multicast and broadcast octets.")
_RprClientDayOutMcastClassBEirFrames_Type = HCPerfTotalCount
_RprClientDayOutMcastClassBEirFrames_Object = MibTableColumn
rprClientDayOutMcastClassBEirFrames = _RprClientDayOutMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 30),
    _RprClientDayOutMcastClassBEirFrames_Type()
)
rprClientDayOutMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassBEirFrames.setDescription("The number of client to MAC classB EIR multicast and broadcast frames.")
_RprClientDayOutMcastClassBEirOctets_Type = HCPerfTotalCount
_RprClientDayOutMcastClassBEirOctets_Object = MibTableColumn
rprClientDayOutMcastClassBEirOctets = _RprClientDayOutMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 31),
    _RprClientDayOutMcastClassBEirOctets_Type()
)
rprClientDayOutMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassBEirOctets.setDescription("The number of client to MAC classB EIR multicast and broadcast octets.")
_RprClientDayOutMcastClassCFrames_Type = HCPerfTotalCount
_RprClientDayOutMcastClassCFrames_Object = MibTableColumn
rprClientDayOutMcastClassCFrames = _RprClientDayOutMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 32),
    _RprClientDayOutMcastClassCFrames_Type()
)
rprClientDayOutMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassCFrames.setDescription("The number of client to MAC classC multicast and broadcast frames.")
_RprClientDayOutMcastClassCOctets_Type = HCPerfTotalCount
_RprClientDayOutMcastClassCOctets_Object = MibTableColumn
rprClientDayOutMcastClassCOctets = _RprClientDayOutMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 3, 1, 33),
    _RprClientDayOutMcastClassCOctets_Type()
)
rprClientDayOutMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayOutMcastClassCOctets.setDescription("The number of client to MAC classC multicast and broadcast octets.")
_RprClientCountersStatsTable_Object = MibTable
rprClientCountersStatsTable = _RprClientCountersStatsTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4)
)
if mibBuilder.loadTexts:
    rprClientCountersStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCountersStatsTable.setDescription("The local station traffic total counters table. The DiscontinuityTime for this table is indicated by ifCounterDiscontinuityTime defined in ifXTable. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprClientCountersStatsEntry_Object = MibTableRow
rprClientCountersStatsEntry = _RprClientCountersStatsEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1)
)
rprClientCountersStatsEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprClientStatsIfIndex"),
)
if mibBuilder.loadTexts:
    rprClientCountersStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCountersStatsEntry.setDescription("An entry in the span stats table.")
_RprClientStatsIfIndex_Type = InterfaceIndex
_RprClientStatsIfIndex_Object = MibTableColumn
rprClientStatsIfIndex = _RprClientStatsIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 1),
    _RprClientStatsIfIndex_Type()
)
rprClientStatsIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprClientStatsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprClientStatsInUcastClassAFrames_Type = Counter64
_RprClientStatsInUcastClassAFrames_Object = MibTableColumn
rprClientStatsInUcastClassAFrames = _RprClientStatsInUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 2),
    _RprClientStatsInUcastClassAFrames_Type()
)
rprClientStatsInUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassAFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientUcastClassAFrames")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassAFrames.setDescription("The number of MAC to client classA unicast frames.")
_RprClientStatsInUcastClassAOctets_Type = Counter64
_RprClientStatsInUcastClassAOctets_Object = MibTableColumn
rprClientStatsInUcastClassAOctets = _RprClientStatsInUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 3),
    _RprClientStatsInUcastClassAOctets_Type()
)
rprClientStatsInUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassAOctets.setReference("IEEE 802.17 Subclause 7.2.5, toClientUcastClassABytes")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassAOctets.setDescription("The number of MAC to client classA unicast octets.")
_RprClientStatsInUcastClassBCirFrames_Type = Counter64
_RprClientStatsInUcastClassBCirFrames_Object = MibTableColumn
rprClientStatsInUcastClassBCirFrames = _RprClientStatsInUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 4),
    _RprClientStatsInUcastClassBCirFrames_Type()
)
rprClientStatsInUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBCirFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientUcastClassBCirAFrames")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBCirFrames.setDescription("The number of MAC to client classB CIR unicast frames.")
_RprClientStatsInUcastClassBCirOctets_Type = Counter64
_RprClientStatsInUcastClassBCirOctets_Object = MibTableColumn
rprClientStatsInUcastClassBCirOctets = _RprClientStatsInUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 5),
    _RprClientStatsInUcastClassBCirOctets_Type()
)
rprClientStatsInUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBCirOctets.setReference("IEEE 802.17 Subclause 7.2.5, toClientUcastClassBCirBytes")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBCirOctets.setDescription("The number of MAC to client classB CIR unicast octets.")
_RprClientStatsInUcastClassBEirFrames_Type = Counter64
_RprClientStatsInUcastClassBEirFrames_Object = MibTableColumn
rprClientStatsInUcastClassBEirFrames = _RprClientStatsInUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 6),
    _RprClientStatsInUcastClassBEirFrames_Type()
)
rprClientStatsInUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBEirFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientUcastClassBEirFrames")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBEirFrames.setDescription("The number of MAC to client classB EIR unicast frames.")
_RprClientStatsInUcastClassBEirOctets_Type = Counter64
_RprClientStatsInUcastClassBEirOctets_Object = MibTableColumn
rprClientStatsInUcastClassBEirOctets = _RprClientStatsInUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 7),
    _RprClientStatsInUcastClassBEirOctets_Type()
)
rprClientStatsInUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBEirOctets.setReference("IEEE 802.17 Subclause 7.2.5, toClientUcastClassBEirBytes")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassBEirOctets.setDescription("The number of MAC to client classB EIR unicast octets.")
_RprClientStatsInUcastClassCFrames_Type = Counter64
_RprClientStatsInUcastClassCFrames_Object = MibTableColumn
rprClientStatsInUcastClassCFrames = _RprClientStatsInUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 8),
    _RprClientStatsInUcastClassCFrames_Type()
)
rprClientStatsInUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassCFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientUcastClassCFrames")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassCFrames.setDescription("The number of MAC to client classC unicast frames.")
_RprClientStatsInUcastClassCOctets_Type = Counter64
_RprClientStatsInUcastClassCOctets_Object = MibTableColumn
rprClientStatsInUcastClassCOctets = _RprClientStatsInUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 9),
    _RprClientStatsInUcastClassCOctets_Type()
)
rprClientStatsInUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassCOctets.setReference("IEEE 802.17 Subclause 7.2.5, toClientUcastClassCBytes")
if mibBuilder.loadTexts:
    rprClientStatsInUcastClassCOctets.setDescription("The number of MAC to client classC unicast octets.")
_RprClientStatsInMcastClassAFrames_Type = Counter64
_RprClientStatsInMcastClassAFrames_Object = MibTableColumn
rprClientStatsInMcastClassAFrames = _RprClientStatsInMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 10),
    _RprClientStatsInMcastClassAFrames_Type()
)
rprClientStatsInMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassAFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientMcastClassAFrames")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassAFrames.setDescription("The number of MAC to client classA multicast and broadcast frames")
_RprClientStatsInMcastClassAOctets_Type = Counter64
_RprClientStatsInMcastClassAOctets_Object = MibTableColumn
rprClientStatsInMcastClassAOctets = _RprClientStatsInMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 11),
    _RprClientStatsInMcastClassAOctets_Type()
)
rprClientStatsInMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassAOctets.setReference("IEEE 802.17 Subclause 7.2.5, toClientMcastClassABytes")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassAOctets.setDescription("The number of MAC to client classA multicast and broadcast octets")
_RprClientStatsInMcastClassBCirFrames_Type = Counter64
_RprClientStatsInMcastClassBCirFrames_Object = MibTableColumn
rprClientStatsInMcastClassBCirFrames = _RprClientStatsInMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 12),
    _RprClientStatsInMcastClassBCirFrames_Type()
)
rprClientStatsInMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBCirFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientMcastClassBCirFrames")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBCirFrames.setDescription("The number of MAC to client classB CIR multicast and broadcast frames")
_RprClientStatsInMcastClassBCirOctets_Type = Counter64
_RprClientStatsInMcastClassBCirOctets_Object = MibTableColumn
rprClientStatsInMcastClassBCirOctets = _RprClientStatsInMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 13),
    _RprClientStatsInMcastClassBCirOctets_Type()
)
rprClientStatsInMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBCirOctets.setReference("IEEE 802.17 Subclause 7.2.5, toClientMcastClassBCirBytes")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBCirOctets.setDescription("The number of MAC to client classB CIR multicast and broadcast octets")
_RprClientStatsInMcastClassBEirFrames_Type = Counter64
_RprClientStatsInMcastClassBEirFrames_Object = MibTableColumn
rprClientStatsInMcastClassBEirFrames = _RprClientStatsInMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 14),
    _RprClientStatsInMcastClassBEirFrames_Type()
)
rprClientStatsInMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBEirFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientMcastClassBEirFrames")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBEirFrames.setDescription("The number of MAC to client classB EIR multicast and broadcast frames")
_RprClientStatsInMcastClassBEirOctets_Type = Counter64
_RprClientStatsInMcastClassBEirOctets_Object = MibTableColumn
rprClientStatsInMcastClassBEirOctets = _RprClientStatsInMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 15),
    _RprClientStatsInMcastClassBEirOctets_Type()
)
rprClientStatsInMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBEirOctets.setReference("IEEE 802.17 Subclause 7.2.5, toClientMcastClassBEirBytes")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassBEirOctets.setDescription("The number of MAC to client classB EIR multicast and broadcast octets")
_RprClientStatsInMcastClassCFrames_Type = Counter64
_RprClientStatsInMcastClassCFrames_Object = MibTableColumn
rprClientStatsInMcastClassCFrames = _RprClientStatsInMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 16),
    _RprClientStatsInMcastClassCFrames_Type()
)
rprClientStatsInMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassCFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientMcastClassCFrames")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassCFrames.setDescription("The number of MAC to client classC multicast and broadcast frames")
_RprClientStatsInMcastClassCOctets_Type = Counter64
_RprClientStatsInMcastClassCOctets_Object = MibTableColumn
rprClientStatsInMcastClassCOctets = _RprClientStatsInMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 17),
    _RprClientStatsInMcastClassCOctets_Type()
)
rprClientStatsInMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassCOctets.setReference("IEEE 802.17 Subclause 7.2.5, toClientMcastClassCBytes")
if mibBuilder.loadTexts:
    rprClientStatsInMcastClassCOctets.setDescription("The number of MAC to client classC multicast and broadcast octets")
_RprClientStatsInBcastFrames_Type = Counter64
_RprClientStatsInBcastFrames_Object = MibTableColumn
rprClientStatsInBcastFrames = _RprClientStatsInBcastFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 18),
    _RprClientStatsInBcastFrames_Type()
)
rprClientStatsInBcastFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsInBcastFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsInBcastFrames.setReference("IEEE 802.17 Subclause 7.2.5, toClientBcastFrames")
if mibBuilder.loadTexts:
    rprClientStatsInBcastFrames.setDescription("The number of MAC to client broadcast frames. This is used only when deriving the multicast and broadcast packet counters for the interface MIB.")
_RprClientStatsOutUcastClassAFrames_Type = Counter64
_RprClientStatsOutUcastClassAFrames_Object = MibTableColumn
rprClientStatsOutUcastClassAFrames = _RprClientStatsOutUcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 19),
    _RprClientStatsOutUcastClassAFrames_Type()
)
rprClientStatsOutUcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassAFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientUcastClassAFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassAFrames.setDescription("The number of client to MAC classA unicast frames.")
_RprClientStatsOutUcastClassAOctets_Type = Counter64
_RprClientStatsOutUcastClassAOctets_Object = MibTableColumn
rprClientStatsOutUcastClassAOctets = _RprClientStatsOutUcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 20),
    _RprClientStatsOutUcastClassAOctets_Type()
)
rprClientStatsOutUcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassAOctets.setReference("IEEE 802.17 Subclause 7.2.5, fromClientUcastClassABytes")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassAOctets.setDescription("The number of client to MAC classA unicast octets.")
_RprClientStatsOutUcastClassBCirFrames_Type = Counter64
_RprClientStatsOutUcastClassBCirFrames_Object = MibTableColumn
rprClientStatsOutUcastClassBCirFrames = _RprClientStatsOutUcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 21),
    _RprClientStatsOutUcastClassBCirFrames_Type()
)
rprClientStatsOutUcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBCirFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientUcastClassBCirFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBCirFrames.setDescription("The number of client to MAC classB CIR unicast frames.")
_RprClientStatsOutUcastClassBCirOctets_Type = Counter64
_RprClientStatsOutUcastClassBCirOctets_Object = MibTableColumn
rprClientStatsOutUcastClassBCirOctets = _RprClientStatsOutUcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 22),
    _RprClientStatsOutUcastClassBCirOctets_Type()
)
rprClientStatsOutUcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBCirOctets.setReference("IEEE 802.17 Subclause 7.2.5, fromClientUcastClassBCirBytes")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBCirOctets.setDescription("The number of client to MAC classB CIR unicast octets.")
_RprClientStatsOutUcastClassBEirFrames_Type = Counter64
_RprClientStatsOutUcastClassBEirFrames_Object = MibTableColumn
rprClientStatsOutUcastClassBEirFrames = _RprClientStatsOutUcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 23),
    _RprClientStatsOutUcastClassBEirFrames_Type()
)
rprClientStatsOutUcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBEirFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientUcastClassBEirFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBEirFrames.setDescription("The number of client to MAC classB EIR unicast frames")
_RprClientStatsOutUcastClassBEirOctets_Type = Counter64
_RprClientStatsOutUcastClassBEirOctets_Object = MibTableColumn
rprClientStatsOutUcastClassBEirOctets = _RprClientStatsOutUcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 24),
    _RprClientStatsOutUcastClassBEirOctets_Type()
)
rprClientStatsOutUcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBEirOctets.setReference("IEEE 802.17 Subclause 7.2.5, fromClientUcastClassBEirBytes")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassBEirOctets.setDescription("The number of client to MAC classB EIR unicast octets")
_RprClientStatsOutUcastClassCFrames_Type = Counter64
_RprClientStatsOutUcastClassCFrames_Object = MibTableColumn
rprClientStatsOutUcastClassCFrames = _RprClientStatsOutUcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 25),
    _RprClientStatsOutUcastClassCFrames_Type()
)
rprClientStatsOutUcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassCFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientUcastClassCFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassCFrames.setDescription("The number of client to MAC classC unicast frames")
_RprClientStatsOutUcastClassCOctets_Type = Counter64
_RprClientStatsOutUcastClassCOctets_Object = MibTableColumn
rprClientStatsOutUcastClassCOctets = _RprClientStatsOutUcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 26),
    _RprClientStatsOutUcastClassCOctets_Type()
)
rprClientStatsOutUcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassCOctets.setReference("IEEE 802.17 Subclause 7.2.5, fromClientUcastClassCBytes")
if mibBuilder.loadTexts:
    rprClientStatsOutUcastClassCOctets.setDescription("The number of client to MAC classC unicast octets")
_RprClientStatsOutMcastClassAFrames_Type = Counter64
_RprClientStatsOutMcastClassAFrames_Object = MibTableColumn
rprClientStatsOutMcastClassAFrames = _RprClientStatsOutMcastClassAFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 27),
    _RprClientStatsOutMcastClassAFrames_Type()
)
rprClientStatsOutMcastClassAFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassAFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassAFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientMcastClassAFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassAFrames.setDescription("The number of client to MAC classA multicast and broadcast frames.")
_RprClientStatsOutMcastClassAOctets_Type = Counter64
_RprClientStatsOutMcastClassAOctets_Object = MibTableColumn
rprClientStatsOutMcastClassAOctets = _RprClientStatsOutMcastClassAOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 28),
    _RprClientStatsOutMcastClassAOctets_Type()
)
rprClientStatsOutMcastClassAOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassAOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassAOctets.setReference("IEEE 802.17 Subclause 7.2.5, fromClientMcastClassABytes")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassAOctets.setDescription("The number of client to MAC classA multicast and broadcast octets.")
_RprClientStatsOutMcastClassBCirFrames_Type = Counter64
_RprClientStatsOutMcastClassBCirFrames_Object = MibTableColumn
rprClientStatsOutMcastClassBCirFrames = _RprClientStatsOutMcastClassBCirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 29),
    _RprClientStatsOutMcastClassBCirFrames_Type()
)
rprClientStatsOutMcastClassBCirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBCirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBCirFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientMcastClassBCirFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBCirFrames.setDescription("The number of client to MAC classB CIR multicast and broadcast frames.")
_RprClientStatsOutMcastClassBCirOctets_Type = Counter64
_RprClientStatsOutMcastClassBCirOctets_Object = MibTableColumn
rprClientStatsOutMcastClassBCirOctets = _RprClientStatsOutMcastClassBCirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 30),
    _RprClientStatsOutMcastClassBCirOctets_Type()
)
rprClientStatsOutMcastClassBCirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBCirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBCirOctets.setReference("IEEE 802.17 Subclause 7.2.5, fromClientMcastClassBCirBytes")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBCirOctets.setDescription("The number of client to MAC classB CIR multicast and broadcast octets.")
_RprClientStatsOutMcastClassBEirFrames_Type = Counter64
_RprClientStatsOutMcastClassBEirFrames_Object = MibTableColumn
rprClientStatsOutMcastClassBEirFrames = _RprClientStatsOutMcastClassBEirFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 31),
    _RprClientStatsOutMcastClassBEirFrames_Type()
)
rprClientStatsOutMcastClassBEirFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBEirFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBEirFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientMcastClassBEirFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBEirFrames.setDescription("The number of client to MAC classB EIR multicast and broadcast frames.")
_RprClientStatsOutMcastClassBEirOctets_Type = Counter64
_RprClientStatsOutMcastClassBEirOctets_Object = MibTableColumn
rprClientStatsOutMcastClassBEirOctets = _RprClientStatsOutMcastClassBEirOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 32),
    _RprClientStatsOutMcastClassBEirOctets_Type()
)
rprClientStatsOutMcastClassBEirOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBEirOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBEirOctets.setReference("IEEE 802.17 Subclause 7.2.5, fromClientMcastClassBEirBytes")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassBEirOctets.setDescription("The number of client to MAC classB EIR multicast and broadcast octets.")
_RprClientStatsOutMcastClassCFrames_Type = Counter64
_RprClientStatsOutMcastClassCFrames_Object = MibTableColumn
rprClientStatsOutMcastClassCFrames = _RprClientStatsOutMcastClassCFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 33),
    _RprClientStatsOutMcastClassCFrames_Type()
)
rprClientStatsOutMcastClassCFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassCFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassCFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientMcastClassCFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassCFrames.setDescription("The number of client to MAC classC multicast and broadcast frames.")
_RprClientStatsOutMcastClassCOctets_Type = Counter64
_RprClientStatsOutMcastClassCOctets_Object = MibTableColumn
rprClientStatsOutMcastClassCOctets = _RprClientStatsOutMcastClassCOctets_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 34),
    _RprClientStatsOutMcastClassCOctets_Type()
)
rprClientStatsOutMcastClassCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassCOctets.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassCOctets.setReference("IEEE 802.17 Subclause 7.2.5, fromClientMcastClassCBytes")
if mibBuilder.loadTexts:
    rprClientStatsOutMcastClassCOctets.setDescription("The number of client to MAC classC multicast and broadcast octets.")
_RprClientStatsOutBcastFrames_Type = Counter64
_RprClientStatsOutBcastFrames_Object = MibTableColumn
rprClientStatsOutBcastFrames = _RprClientStatsOutBcastFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 4, 4, 1, 35),
    _RprClientStatsOutBcastFrames_Type()
)
rprClientStatsOutBcastFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprClientStatsOutBcastFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsOutBcastFrames.setReference("IEEE 802.17 Subclause 7.2.5, fromClientBcastFrames")
if mibBuilder.loadTexts:
    rprClientStatsOutBcastFrames.setDescription("The number of client to MAC broadcast frames. This is used only when deriving the multicast and broadcast packet counters for the interface MIB.")
_RprSpanErrorCounters_ObjectIdentity = ObjectIdentity
rprSpanErrorCounters = _RprSpanErrorCounters_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 1, 5)
)
_RprSpanErrorCountersCurrentTable_Object = MibTable
rprSpanErrorCountersCurrentTable = _RprSpanErrorCountersCurrentTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    rprSpanErrorCountersCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCountersCurrentTable.setDescription("The RPR Errors Current counters table. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprSpanErrorCountersCurrentEntry_Object = MibTableRow
rprSpanErrorCountersCurrentEntry = _RprSpanErrorCountersCurrentEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1)
)
rprSpanErrorCountersCurrentEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentSpan"),
)
if mibBuilder.loadTexts:
    rprSpanErrorCountersCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCountersCurrentEntry.setDescription("Errors statistics for the current interval of a particular span of a particular RPR interface. The corresponding instance of rprIfTimeElapsed indicates the number of seconds which have elapsed so far in the current interval.")
_RprSpanErrorCurrentIfIndex_Type = InterfaceIndex
_RprSpanErrorCurrentIfIndex_Object = MibTableColumn
rprSpanErrorCurrentIfIndex = _RprSpanErrorCurrentIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 1),
    _RprSpanErrorCurrentIfIndex_Type()
)
rprSpanErrorCurrentIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentIfIndex.setReference("RFC 2863, ifIndex")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanErrorCurrentSpan_Type = RprSpan
_RprSpanErrorCurrentSpan_Object = MibTableColumn
rprSpanErrorCurrentSpan = _RprSpanErrorCurrentSpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 2),
    _RprSpanErrorCurrentSpan_Type()
)
rprSpanErrorCurrentSpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentSpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentSpan.setDescription("An indication of the span of the interface for which this row contains information.")
_RprSpanErrorCurrentTtlExpFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentTtlExpFrames_Object = MibTableColumn
rprSpanErrorCurrentTtlExpFrames = _RprSpanErrorCurrentTtlExpFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 3),
    _RprSpanErrorCurrentTtlExpFrames_Type()
)
rprSpanErrorCurrentTtlExpFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentTtlExpFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentTtlExpFrames.setDescription("The number of received (PHY to MAC) data frames that were dropped due to zero Time To Live (TTL).")
_RprSpanErrorCurrentTooLongFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentTooLongFrames_Object = MibTableColumn
rprSpanErrorCurrentTooLongFrames = _RprSpanErrorCurrentTooLongFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 4),
    _RprSpanErrorCurrentTooLongFrames_Type()
)
rprSpanErrorCurrentTooLongFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentTooLongFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentTooLongFrames.setDescription("The number of received (PHY to MAC) frames that exceed the maximum permitted frame size.")
_RprSpanErrorCurrentTooShortFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentTooShortFrames_Object = MibTableColumn
rprSpanErrorCurrentTooShortFrames = _RprSpanErrorCurrentTooShortFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 5),
    _RprSpanErrorCurrentTooShortFrames_Type()
)
rprSpanErrorCurrentTooShortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentTooShortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentTooShortFrames.setDescription("The number of received (PHY to MAC) frames shortest than the minimum permitted frame size.")
_RprSpanErrorCurrentBadHecFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentBadHecFrames_Object = MibTableColumn
rprSpanErrorCurrentBadHecFrames = _RprSpanErrorCurrentBadHecFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 6),
    _RprSpanErrorCurrentBadHecFrames_Type()
)
rprSpanErrorCurrentBadHecFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentBadHecFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentBadHecFrames.setDescription("The number of received (PHY to MAC) frames with HEC error.")
_RprSpanErrorCurrentBadFcsFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentBadFcsFrames_Object = MibTableColumn
rprSpanErrorCurrentBadFcsFrames = _RprSpanErrorCurrentBadFcsFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 7),
    _RprSpanErrorCurrentBadFcsFrames_Type()
)
rprSpanErrorCurrentBadFcsFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentBadFcsFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentBadFcsFrames.setDescription("The number of received (PHY to MAC) data and control frames where the fcs value did not match the expected fcs value. This includes data frames passed to the client as a result of rprIfMacOperModes being not set to dropBadFcs.")
_RprSpanErrorCurrentSelfSrcUcastFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentSelfSrcUcastFrames_Object = MibTableColumn
rprSpanErrorCurrentSelfSrcUcastFrames = _RprSpanErrorCurrentSelfSrcUcastFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 8),
    _RprSpanErrorCurrentSelfSrcUcastFrames_Type()
)
rprSpanErrorCurrentSelfSrcUcastFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentSelfSrcUcastFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentSelfSrcUcastFrames.setDescription("The number of received (PHY to MAC) unicast frames that were transmitted by the station itself i.e. the source MAC is equal to the interface MAC.")
_RprSpanErrorCurrentPmdAbortFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentPmdAbortFrames_Object = MibTableColumn
rprSpanErrorCurrentPmdAbortFrames = _RprSpanErrorCurrentPmdAbortFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 9),
    _RprSpanErrorCurrentPmdAbortFrames_Type()
)
rprSpanErrorCurrentPmdAbortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentPmdAbortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentPmdAbortFrames.setDescription("The number of received (PHY to MAC) frames that were aborted by the PMD.")
_RprSpanErrorCurrentBadAddrFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentBadAddrFrames_Object = MibTableColumn
rprSpanErrorCurrentBadAddrFrames = _RprSpanErrorCurrentBadAddrFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 10),
    _RprSpanErrorCurrentBadAddrFrames_Type()
)
rprSpanErrorCurrentBadAddrFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentBadAddrFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentBadAddrFrames.setDescription("The number of received (PHY to MAC) frames with invalid SA value.")
_RprSpanErrorCurrentBadParityFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentBadParityFrames_Object = MibTableColumn
rprSpanErrorCurrentBadParityFrames = _RprSpanErrorCurrentBadParityFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 11),
    _RprSpanErrorCurrentBadParityFrames_Type()
)
rprSpanErrorCurrentBadParityFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentBadParityFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentBadParityFrames.setDescription("The number of received (PHY to MAC) frames parity value not matching the expected parity value")
_RprSpanErrorCurrentContainedFrames_Type = HCPerfCurrentCount
_RprSpanErrorCurrentContainedFrames_Object = MibTableColumn
rprSpanErrorCurrentContainedFrames = _RprSpanErrorCurrentContainedFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 12),
    _RprSpanErrorCurrentContainedFrames_Type()
)
rprSpanErrorCurrentContainedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentContainedFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentContainedFrames.setDescription("The number of received (PHY to MAC) frames that were removed due to context containment")
_RprSpanErrorCurrentScffErrors_Type = HCPerfCurrentCount
_RprSpanErrorCurrentScffErrors_Object = MibTableColumn
rprSpanErrorCurrentScffErrors = _RprSpanErrorCurrentScffErrors_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 13),
    _RprSpanErrorCurrentScffErrors_Type()
)
rprSpanErrorCurrentScffErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentScffErrors.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentScffErrors.setDescription("The number of received (PHY to MAC) errored SCFF, with bad parity, bad FCS, or both.")
_RprSpanErrorCurrentErroredSeconds_Type = HCPerfCurrentCount
_RprSpanErrorCurrentErroredSeconds_Object = MibTableColumn
rprSpanErrorCurrentErroredSeconds = _RprSpanErrorCurrentErroredSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 14),
    _RprSpanErrorCurrentErroredSeconds_Type()
)
rprSpanErrorCurrentErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentErroredSeconds.setDescription("The number of errored seconds.")
_RprSpanErrorCurrentSeverelyErroredSeconds_Type = HCPerfCurrentCount
_RprSpanErrorCurrentSeverelyErroredSeconds_Object = MibTableColumn
rprSpanErrorCurrentSeverelyErroredSeconds = _RprSpanErrorCurrentSeverelyErroredSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 15),
    _RprSpanErrorCurrentSeverelyErroredSeconds_Type()
)
rprSpanErrorCurrentSeverelyErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentSeverelyErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentSeverelyErroredSeconds.setDescription("The number of severely errored seconds.")
_RprSpanErrorCurrentUnavailableSeconds_Type = HCPerfCurrentCount
_RprSpanErrorCurrentUnavailableSeconds_Object = MibTableColumn
rprSpanErrorCurrentUnavailableSeconds = _RprSpanErrorCurrentUnavailableSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 1, 1, 16),
    _RprSpanErrorCurrentUnavailableSeconds_Type()
)
rprSpanErrorCurrentUnavailableSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentUnavailableSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCurrentUnavailableSeconds.setDescription("The number of unavailable seconds.")
_RprSpanErrorCountersIntervalTable_Object = MibTable
rprSpanErrorCountersIntervalTable = _RprSpanErrorCountersIntervalTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2)
)
if mibBuilder.loadTexts:
    rprSpanErrorCountersIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCountersIntervalTable.setDescription("The RPR Errors Interval counters table. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprSpanErrorCountersIntervalEntry_Object = MibTableRow
rprSpanErrorCountersIntervalEntry = _RprSpanErrorCountersIntervalEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1)
)
rprSpanErrorCountersIntervalEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalSpan"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalNumber"),
)
if mibBuilder.loadTexts:
    rprSpanErrorCountersIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCountersIntervalEntry.setDescription("Error statistics collected for a particular interval of a particular span of a particular RPR interface. The corresponding instance of rprIfValidIntervals indicates the number of intervals for which the set of statistics is available.")
_RprSpanErrorIntervalIfIndex_Type = InterfaceIndex
_RprSpanErrorIntervalIfIndex_Object = MibTableColumn
rprSpanErrorIntervalIfIndex = _RprSpanErrorIntervalIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 1),
    _RprSpanErrorIntervalIfIndex_Type()
)
rprSpanErrorIntervalIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanErrorIntervalSpan_Type = RprSpan
_RprSpanErrorIntervalSpan_Object = MibTableColumn
rprSpanErrorIntervalSpan = _RprSpanErrorIntervalSpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 2),
    _RprSpanErrorIntervalSpan_Type()
)
rprSpanErrorIntervalSpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalSpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalSpan.setDescription("An indication of the span of the interface for which this row contains information.")


class _RprSpanErrorIntervalNumber_Type(Unsigned32):
    """Custom type rprSpanErrorIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_RprSpanErrorIntervalNumber_Type.__name__ = "Unsigned32"
_RprSpanErrorIntervalNumber_Object = MibTableColumn
rprSpanErrorIntervalNumber = _RprSpanErrorIntervalNumber_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 3),
    _RprSpanErrorIntervalNumber_Type()
)
rprSpanErrorIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and interval identified by N is the interval immediately preceding the one identified by N-1.")
_RprSpanErrorIntervalValidData_Type = TruthValue
_RprSpanErrorIntervalValidData_Object = MibTableColumn
rprSpanErrorIntervalValidData = _RprSpanErrorIntervalValidData_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 4),
    _RprSpanErrorIntervalValidData_Type()
)
rprSpanErrorIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalValidData.setDescription("This variable indicates if the data for this interval is valid. It will be valid if it contains data for 900 seconds plus or minus 10 seconds.")


class _RprSpanErrorIntervalTimeElapsed_Type(Unsigned32):
    """Custom type rprSpanErrorIntervalTimeElapsed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_RprSpanErrorIntervalTimeElapsed_Type.__name__ = "Unsigned32"
_RprSpanErrorIntervalTimeElapsed_Object = MibTableColumn
rprSpanErrorIntervalTimeElapsed = _RprSpanErrorIntervalTimeElapsed_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 5),
    _RprSpanErrorIntervalTimeElapsed_Type()
)
rprSpanErrorIntervalTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTimeElapsed.setUnits("Seconds")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTimeElapsed.setDescription("The duration of a particular interval in seconds. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")
_RprSpanErrorIntervalTtlExpFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalTtlExpFrames_Object = MibTableColumn
rprSpanErrorIntervalTtlExpFrames = _RprSpanErrorIntervalTtlExpFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 6),
    _RprSpanErrorIntervalTtlExpFrames_Type()
)
rprSpanErrorIntervalTtlExpFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTtlExpFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTtlExpFrames.setDescription("The number of received (PHY to MAC) frames that were dropped due to zero Time To Live (TTL) in a particular interval in the past 24 hours")
_RprSpanErrorIntervalTooLongFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalTooLongFrames_Object = MibTableColumn
rprSpanErrorIntervalTooLongFrames = _RprSpanErrorIntervalTooLongFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 7),
    _RprSpanErrorIntervalTooLongFrames_Type()
)
rprSpanErrorIntervalTooLongFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTooLongFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTooLongFrames.setDescription("The number of received (PHY to MAC) frames that exceed the maximum permitted frame size in a particular interval in the past 24 hours")
_RprSpanErrorIntervalTooShortFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalTooShortFrames_Object = MibTableColumn
rprSpanErrorIntervalTooShortFrames = _RprSpanErrorIntervalTooShortFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 8),
    _RprSpanErrorIntervalTooShortFrames_Type()
)
rprSpanErrorIntervalTooShortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTooShortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalTooShortFrames.setDescription("The number of received (PHY to MAC) frames shortest than the minimum permitted frame size in a particular interval in the past 24 hours.")
_RprSpanErrorIntervalBadHecFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalBadHecFrames_Object = MibTableColumn
rprSpanErrorIntervalBadHecFrames = _RprSpanErrorIntervalBadHecFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 9),
    _RprSpanErrorIntervalBadHecFrames_Type()
)
rprSpanErrorIntervalBadHecFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalBadHecFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalBadHecFrames.setDescription("The number of received (PHY to MAC) frames with HEC error in a particular interval in the past 24 hours")
_RprSpanErrorIntervalBadFcsFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalBadFcsFrames_Object = MibTableColumn
rprSpanErrorIntervalBadFcsFrames = _RprSpanErrorIntervalBadFcsFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 10),
    _RprSpanErrorIntervalBadFcsFrames_Type()
)
rprSpanErrorIntervalBadFcsFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalBadFcsFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalBadFcsFrames.setDescription("The number of received (PHY to MAC) data and control frames where the fcs value did not match the expected fcs value. This includes data frames passed to the client as a result of rprIfMacOperModes being not set to dropBadFcs.")
_RprSpanErrorIntervalSelfSrcUcastFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalSelfSrcUcastFrames_Object = MibTableColumn
rprSpanErrorIntervalSelfSrcUcastFrames = _RprSpanErrorIntervalSelfSrcUcastFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 11),
    _RprSpanErrorIntervalSelfSrcUcastFrames_Type()
)
rprSpanErrorIntervalSelfSrcUcastFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalSelfSrcUcastFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalSelfSrcUcastFrames.setDescription("The number of received (PHY to MAC) unicast frames that were transmitted by the station itself i.e. the source MAC is equal to the interface MAC, in a particular interval in the past 24 hours")
_RprSpanErrorIntervalPmdAbortFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalPmdAbortFrames_Object = MibTableColumn
rprSpanErrorIntervalPmdAbortFrames = _RprSpanErrorIntervalPmdAbortFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 12),
    _RprSpanErrorIntervalPmdAbortFrames_Type()
)
rprSpanErrorIntervalPmdAbortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalPmdAbortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalPmdAbortFrames.setDescription("The number of received (PHY to MAC) unicast frames that were aborted by the PMD layer, in a particular interval in the past 24 hours")
_RprSpanErrorIntervalBadAddrFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalBadAddrFrames_Object = MibTableColumn
rprSpanErrorIntervalBadAddrFrames = _RprSpanErrorIntervalBadAddrFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 13),
    _RprSpanErrorIntervalBadAddrFrames_Type()
)
rprSpanErrorIntervalBadAddrFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalBadAddrFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalBadAddrFrames.setDescription("The number of received (PHY to MAC) frames with invalid SA value.")
_RprSpanErrorIntervalBadParityFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalBadParityFrames_Object = MibTableColumn
rprSpanErrorIntervalBadParityFrames = _RprSpanErrorIntervalBadParityFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 14),
    _RprSpanErrorIntervalBadParityFrames_Type()
)
rprSpanErrorIntervalBadParityFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalBadParityFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalBadParityFrames.setDescription("The number of received (PHY to MAC) frames parity value not matching the expected parity value")
_RprSpanErrorIntervalContainedFrames_Type = HCPerfIntervalCount
_RprSpanErrorIntervalContainedFrames_Object = MibTableColumn
rprSpanErrorIntervalContainedFrames = _RprSpanErrorIntervalContainedFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 15),
    _RprSpanErrorIntervalContainedFrames_Type()
)
rprSpanErrorIntervalContainedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalContainedFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalContainedFrames.setDescription("The number of received (PHY to MAC) frames that were removed due to context containment")
_RprSpanErrorIntervalScffErrors_Type = HCPerfIntervalCount
_RprSpanErrorIntervalScffErrors_Object = MibTableColumn
rprSpanErrorIntervalScffErrors = _RprSpanErrorIntervalScffErrors_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 16),
    _RprSpanErrorIntervalScffErrors_Type()
)
rprSpanErrorIntervalScffErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalScffErrors.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalScffErrors.setDescription("The number of received (PHY to MAC) errored SCFF, with bad parity, bad FCS, or both.")
_RprSpanErrorIntervalErroredSeconds_Type = HCPerfIntervalCount
_RprSpanErrorIntervalErroredSeconds_Object = MibTableColumn
rprSpanErrorIntervalErroredSeconds = _RprSpanErrorIntervalErroredSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 17),
    _RprSpanErrorIntervalErroredSeconds_Type()
)
rprSpanErrorIntervalErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalErroredSeconds.setDescription("The number of errored seconds.")
_RprSpanErrorIntervalSeverelyErroredSeconds_Type = HCPerfIntervalCount
_RprSpanErrorIntervalSeverelyErroredSeconds_Object = MibTableColumn
rprSpanErrorIntervalSeverelyErroredSeconds = _RprSpanErrorIntervalSeverelyErroredSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 18),
    _RprSpanErrorIntervalSeverelyErroredSeconds_Type()
)
rprSpanErrorIntervalSeverelyErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalSeverelyErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalSeverelyErroredSeconds.setDescription("The number of severely errored seconds.")
_RprSpanErrorIntervalUnavailableSeconds_Type = HCPerfIntervalCount
_RprSpanErrorIntervalUnavailableSeconds_Object = MibTableColumn
rprSpanErrorIntervalUnavailableSeconds = _RprSpanErrorIntervalUnavailableSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 2, 1, 19),
    _RprSpanErrorIntervalUnavailableSeconds_Type()
)
rprSpanErrorIntervalUnavailableSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalUnavailableSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorIntervalUnavailableSeconds.setDescription("The number of unavailable seconds.")
_RprSpanErrorCountersDayTable_Object = MibTable
rprSpanErrorCountersDayTable = _RprSpanErrorCountersDayTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3)
)
if mibBuilder.loadTexts:
    rprSpanErrorCountersDayTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCountersDayTable.setDescription("The RPR Mac Error Day Table contains the cumulative sum of the various statistics for the 24 hour period preceding the current interval. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprSpanErrorCountersDayEntry_Object = MibTableRow
rprSpanErrorCountersDayEntry = _RprSpanErrorCountersDayEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1)
)
rprSpanErrorCountersDayEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorDaySpan"),
)
if mibBuilder.loadTexts:
    rprSpanErrorCountersDayEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCountersDayEntry.setDescription("An entry in the RPR Error Day table.")
_RprSpanErrorDayIfIndex_Type = InterfaceIndex
_RprSpanErrorDayIfIndex_Object = MibTableColumn
rprSpanErrorDayIfIndex = _RprSpanErrorDayIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 1),
    _RprSpanErrorDayIfIndex_Type()
)
rprSpanErrorDayIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorDayIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanErrorDaySpan_Type = RprSpan
_RprSpanErrorDaySpan_Object = MibTableColumn
rprSpanErrorDaySpan = _RprSpanErrorDaySpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 2),
    _RprSpanErrorDaySpan_Type()
)
rprSpanErrorDaySpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorDaySpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDaySpan.setDescription("An indication of the span of the interface for which this row contains information.")
_RprSpanErrorDayTtlExpFrames_Type = HCPerfTotalCount
_RprSpanErrorDayTtlExpFrames_Object = MibTableColumn
rprSpanErrorDayTtlExpFrames = _RprSpanErrorDayTtlExpFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 3),
    _RprSpanErrorDayTtlExpFrames_Type()
)
rprSpanErrorDayTtlExpFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayTtlExpFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayTtlExpFrames.setDescription("The number of received (PHY to MAC) frames that were dropped due to zero Time To Live (TTL).")
_RprSpanErrorDayTooLongFrames_Type = HCPerfTotalCount
_RprSpanErrorDayTooLongFrames_Object = MibTableColumn
rprSpanErrorDayTooLongFrames = _RprSpanErrorDayTooLongFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 4),
    _RprSpanErrorDayTooLongFrames_Type()
)
rprSpanErrorDayTooLongFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayTooLongFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayTooLongFrames.setDescription("The number of received (PHY to MAC) frames that exceed the maximum permitted frame size.")
_RprSpanErrorDayTooShortFrames_Type = HCPerfTotalCount
_RprSpanErrorDayTooShortFrames_Object = MibTableColumn
rprSpanErrorDayTooShortFrames = _RprSpanErrorDayTooShortFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 5),
    _RprSpanErrorDayTooShortFrames_Type()
)
rprSpanErrorDayTooShortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayTooShortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayTooShortFrames.setDescription("The number of received (PHY to MAC) frames shortest than the minimum permitted frame size.")
_RprSpanErrorDayBadHecFrames_Type = HCPerfTotalCount
_RprSpanErrorDayBadHecFrames_Object = MibTableColumn
rprSpanErrorDayBadHecFrames = _RprSpanErrorDayBadHecFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 6),
    _RprSpanErrorDayBadHecFrames_Type()
)
rprSpanErrorDayBadHecFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayBadHecFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayBadHecFrames.setDescription("The number of received (PHY to MAC) frames with HEC error.")
_RprSpanErrorDayBadFcsFrames_Type = HCPerfTotalCount
_RprSpanErrorDayBadFcsFrames_Object = MibTableColumn
rprSpanErrorDayBadFcsFrames = _RprSpanErrorDayBadFcsFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 7),
    _RprSpanErrorDayBadFcsFrames_Type()
)
rprSpanErrorDayBadFcsFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayBadFcsFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayBadFcsFrames.setDescription("The number of received (PHY to MAC) data and control frames where the fcs value did not match the expected fcs value. This includes data frames passed to the client as a result of rprIfMacOperModes being not set to dropBadFcs.")
_RprSpanErrorDaySelfSrcUcastFrames_Type = HCPerfTotalCount
_RprSpanErrorDaySelfSrcUcastFrames_Object = MibTableColumn
rprSpanErrorDaySelfSrcUcastFrames = _RprSpanErrorDaySelfSrcUcastFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 8),
    _RprSpanErrorDaySelfSrcUcastFrames_Type()
)
rprSpanErrorDaySelfSrcUcastFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDaySelfSrcUcastFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDaySelfSrcUcastFrames.setDescription("The number of received (PHY to MAC) unicast frames that were transmitted by the station itself i.e. the source MAC is equal to the interface MAC.")
_RprSpanErrorDayPmdAbortFrames_Type = HCPerfTotalCount
_RprSpanErrorDayPmdAbortFrames_Object = MibTableColumn
rprSpanErrorDayPmdAbortFrames = _RprSpanErrorDayPmdAbortFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 9),
    _RprSpanErrorDayPmdAbortFrames_Type()
)
rprSpanErrorDayPmdAbortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayPmdAbortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayPmdAbortFrames.setDescription("The number of received (PHY to MAC) frames that were aborted by the PMD")
_RprSpanErrorDayBadAddrFrames_Type = HCPerfTotalCount
_RprSpanErrorDayBadAddrFrames_Object = MibTableColumn
rprSpanErrorDayBadAddrFrames = _RprSpanErrorDayBadAddrFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 10),
    _RprSpanErrorDayBadAddrFrames_Type()
)
rprSpanErrorDayBadAddrFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayBadAddrFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayBadAddrFrames.setDescription("The number of received (PHY to MAC) frames with invalid SA value.")
_RprSpanErrorDayBadParityFrames_Type = HCPerfTotalCount
_RprSpanErrorDayBadParityFrames_Object = MibTableColumn
rprSpanErrorDayBadParityFrames = _RprSpanErrorDayBadParityFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 11),
    _RprSpanErrorDayBadParityFrames_Type()
)
rprSpanErrorDayBadParityFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayBadParityFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayBadParityFrames.setDescription("The number of received (PHY to MAC) frames parity value not matching the expected parity value")
_RprSpanErrorDayContainedFrames_Type = HCPerfTotalCount
_RprSpanErrorDayContainedFrames_Object = MibTableColumn
rprSpanErrorDayContainedFrames = _RprSpanErrorDayContainedFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 12),
    _RprSpanErrorDayContainedFrames_Type()
)
rprSpanErrorDayContainedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayContainedFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayContainedFrames.setDescription("The number of received (PHY to MAC) frames that were removed due to context containment")
_RprSpanErrorDayScffErrors_Type = HCPerfTotalCount
_RprSpanErrorDayScffErrors_Object = MibTableColumn
rprSpanErrorDayScffErrors = _RprSpanErrorDayScffErrors_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 13),
    _RprSpanErrorDayScffErrors_Type()
)
rprSpanErrorDayScffErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayScffErrors.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayScffErrors.setDescription("The number of received (PHY to MAC) errored SCFF, with bad parity, bad FCS, or both.")
_RprSpanErrorDayErroredSeconds_Type = HCPerfTotalCount
_RprSpanErrorDayErroredSeconds_Object = MibTableColumn
rprSpanErrorDayErroredSeconds = _RprSpanErrorDayErroredSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 14),
    _RprSpanErrorDayErroredSeconds_Type()
)
rprSpanErrorDayErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayErroredSeconds.setDescription("The number of errored seconds.")
_RprSpanErrorDaySeverelyErroredSeconds_Type = HCPerfTotalCount
_RprSpanErrorDaySeverelyErroredSeconds_Object = MibTableColumn
rprSpanErrorDaySeverelyErroredSeconds = _RprSpanErrorDaySeverelyErroredSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 15),
    _RprSpanErrorDaySeverelyErroredSeconds_Type()
)
rprSpanErrorDaySeverelyErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDaySeverelyErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDaySeverelyErroredSeconds.setDescription("The number of severely errored seconds.")
_RprSpanErrorDayUnavailableSeconds_Type = HCPerfTotalCount
_RprSpanErrorDayUnavailableSeconds_Object = MibTableColumn
rprSpanErrorDayUnavailableSeconds = _RprSpanErrorDayUnavailableSeconds_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 3, 1, 16),
    _RprSpanErrorDayUnavailableSeconds_Type()
)
rprSpanErrorDayUnavailableSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorDayUnavailableSeconds.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorDayUnavailableSeconds.setDescription("The number of unavailable seconds.")
_RprSpanErrorCountersStatsTable_Object = MibTable
rprSpanErrorCountersStatsTable = _RprSpanErrorCountersStatsTable_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4)
)
if mibBuilder.loadTexts:
    rprSpanErrorCountersStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCountersStatsTable.setDescription("The RPR Errors total counters table. The DiscontinuityTime for this table is indicated by ifCounterDiscontinuityTime defined in ifXTable. All attributes in this table are volatile, i.e. will be cleared on system reset.")
_RprSpanErrorCountersStatsEntry_Object = MibTableRow
rprSpanErrorCountersStatsEntry = _RprSpanErrorCountersStatsEntry_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1)
)
rprSpanErrorCountersStatsEntry.setIndexNames(
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsIfIndex"),
    (0, "IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsSpan"),
)
if mibBuilder.loadTexts:
    rprSpanErrorCountersStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorCountersStatsEntry.setDescription("An entry in the span error counter table.")
_RprSpanErrorStatsIfIndex_Type = InterfaceIndex
_RprSpanErrorStatsIfIndex_Object = MibTableColumn
rprSpanErrorStatsIfIndex = _RprSpanErrorStatsIfIndex_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 1),
    _RprSpanErrorStatsIfIndex_Type()
)
rprSpanErrorStatsIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorStatsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsIfIndex.setDescription("The ifIndex of this RPR interface.")
_RprSpanErrorStatsSpan_Type = RprSpan
_RprSpanErrorStatsSpan_Object = MibTableColumn
rprSpanErrorStatsSpan = _RprSpanErrorStatsSpan_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 2),
    _RprSpanErrorStatsSpan_Type()
)
rprSpanErrorStatsSpan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rprSpanErrorStatsSpan.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsSpan.setReference("IEEE 802.17 Subclause 7.2.2, myRi")
if mibBuilder.loadTexts:
    rprSpanErrorStatsSpan.setDescription("An indication of the span of the interface for which this row contains information.")
_RprSpanErrorStatsTtlExpFrames_Type = Counter64
_RprSpanErrorStatsTtlExpFrames_Object = MibTableColumn
rprSpanErrorStatsTtlExpFrames = _RprSpanErrorStatsTtlExpFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 3),
    _RprSpanErrorStatsTtlExpFrames_Type()
)
rprSpanErrorStatsTtlExpFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTtlExpFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTtlExpFrames.setReference("IEEE 802.17 Subclause 7.6.3.6.2, ttlExpiredFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTtlExpFrames.setDescription("The number of received (PHY to MAC) frames that were dropped due to zero Time To Live (TTL).")
_RprSpanErrorStatsTooLongFrames_Type = Counter64
_RprSpanErrorStatsTooLongFrames_Object = MibTableColumn
rprSpanErrorStatsTooLongFrames = _RprSpanErrorStatsTooLongFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 4),
    _RprSpanErrorStatsTooLongFrames_Type()
)
rprSpanErrorStatsTooLongFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTooLongFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTooLongFrames.setReference("IEEE 802.17 Subclause 7.6.3.6.2, tooLongFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTooLongFrames.setDescription("The number of received (PHY to MAC) frames that exceed the maximum permitted frame size.")
_RprSpanErrorStatsTooShortFrames_Type = Counter64
_RprSpanErrorStatsTooShortFrames_Object = MibTableColumn
rprSpanErrorStatsTooShortFrames = _RprSpanErrorStatsTooShortFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 5),
    _RprSpanErrorStatsTooShortFrames_Type()
)
rprSpanErrorStatsTooShortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTooShortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTooShortFrames.setReference("IEEE 802.17 Subclause 7.6.3.6.2, tooShortFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsTooShortFrames.setDescription("The number of received (PHY to MAC) frames shortest than the minimum permitted frame size.")
_RprSpanErrorStatsBadHecFrames_Type = Counter64
_RprSpanErrorStatsBadHecFrames_Object = MibTableColumn
rprSpanErrorStatsBadHecFrames = _RprSpanErrorStatsBadHecFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 6),
    _RprSpanErrorStatsBadHecFrames_Type()
)
rprSpanErrorStatsBadHecFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadHecFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadHecFrames.setReference("IEEE 802.17 Subclause 7.6.3.6.2, badHecFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadHecFrames.setDescription("The number of received (PHY to MAC) frames with HEC error.")
_RprSpanErrorStatsBadFcsFrames_Type = Counter64
_RprSpanErrorStatsBadFcsFrames_Object = MibTableColumn
rprSpanErrorStatsBadFcsFrames = _RprSpanErrorStatsBadFcsFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 7),
    _RprSpanErrorStatsBadFcsFrames_Type()
)
rprSpanErrorStatsBadFcsFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadFcsFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadFcsFrames.setReference("IEEE 802.17 Subclause 7.6.3.6.2, badFcsFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadFcsFrames.setDescription("The number of received (PHY to MAC) data and control frames where the fcs value did not match the expected fcs value. This includes data frames passed to the client as a result of rprIfMacOperModes being not set to dropBadFcs.")
_RprSpanErrorStatsSelfSrcUcastFrames_Type = Counter64
_RprSpanErrorStatsSelfSrcUcastFrames_Object = MibTableColumn
rprSpanErrorStatsSelfSrcUcastFrames = _RprSpanErrorStatsSelfSrcUcastFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 8),
    _RprSpanErrorStatsSelfSrcUcastFrames_Type()
)
rprSpanErrorStatsSelfSrcUcastFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsSelfSrcUcastFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsSelfSrcUcastFrames.setReference("IEEE 802.17 Subclause 7.6.3.8.2, selfSourcedFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsSelfSrcUcastFrames.setDescription("The number of received (PHY to MAC) unicast frames that were transmitted by the station itself i.e. the source MAC is equal to the interface MAC.")
_RprSpanErrorStatsPmdAbortFrames_Type = Counter64
_RprSpanErrorStatsPmdAbortFrames_Object = MibTableColumn
rprSpanErrorStatsPmdAbortFrames = _RprSpanErrorStatsPmdAbortFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 9),
    _RprSpanErrorStatsPmdAbortFrames_Type()
)
rprSpanErrorStatsPmdAbortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsPmdAbortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsPmdAbortFrames.setReference("IEEE 802.17 Subclause 8.2.2, STATUS")
if mibBuilder.loadTexts:
    rprSpanErrorStatsPmdAbortFrames.setDescription("The number of received (PHY to MAC) frames that were aborted by the PMD")
_RprSpanErrorStatsBadAddrFrames_Type = Counter64
_RprSpanErrorStatsBadAddrFrames_Object = MibTableColumn
rprSpanErrorStatsBadAddrFrames = _RprSpanErrorStatsBadAddrFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 10),
    _RprSpanErrorStatsBadAddrFrames_Type()
)
rprSpanErrorStatsBadAddrFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadAddrFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadAddrFrames.setReference("IEEE 802.17 Subclause 7.6.3.6.2, badAddressFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadAddrFrames.setDescription("The number of received (PHY to MAC) frames with invalid SA value.")
_RprSpanErrorStatsBadParityFrames_Type = Counter64
_RprSpanErrorStatsBadParityFrames_Object = MibTableColumn
rprSpanErrorStatsBadParityFrames = _RprSpanErrorStatsBadParityFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 11),
    _RprSpanErrorStatsBadParityFrames_Type()
)
rprSpanErrorStatsBadParityFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadParityFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadParityFrames.setReference("IEEE 802.17 Subclause 7.6.3.6.2, badParityFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsBadParityFrames.setDescription("The number of received (PHY to MAC) frames parity value not matching the expected parity value")
_RprSpanErrorStatsContainedFrames_Type = Counter64
_RprSpanErrorStatsContainedFrames_Object = MibTableColumn
rprSpanErrorStatsContainedFrames = _RprSpanErrorStatsContainedFrames_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 12),
    _RprSpanErrorStatsContainedFrames_Type()
)
rprSpanErrorStatsContainedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsContainedFrames.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsContainedFrames.setReference("IEEE 802.17 Subclause , containedFrames")
if mibBuilder.loadTexts:
    rprSpanErrorStatsContainedFrames.setDescription("The number of received (PHY to MAC) frames that were removed due to context containment")
_RprSpanErrorStatsScffErrors_Type = Counter64
_RprSpanErrorStatsScffErrors_Object = MibTableColumn
rprSpanErrorStatsScffErrors = _RprSpanErrorStatsScffErrors_Object(
    (1, 0, 8802, 17, 1, 1, 1, 5, 4, 1, 13),
    _RprSpanErrorStatsScffErrors_Type()
)
rprSpanErrorStatsScffErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rprSpanErrorStatsScffErrors.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanErrorStatsScffErrors.setReference("IEEE 802.17 Subclause 12.5.1.2, scffErrors")
if mibBuilder.loadTexts:
    rprSpanErrorStatsScffErrors.setDescription("The number of received (PHY to MAC) errored SCFF, with bad parity, bad FCS, or both.")
_RprConformance_ObjectIdentity = ObjectIdentity
rprConformance = _RprConformance_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 2)
)
_RprGroups_ObjectIdentity = ObjectIdentity
rprGroups = _RprGroups_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 2, 1)
)
_RprCompliances_ObjectIdentity = ObjectIdentity
rprCompliances = _RprCompliances_ObjectIdentity(
    (1, 0, 8802, 17, 1, 1, 2, 2)
)

# Managed Objects groups

rprIfGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 1)
)
rprIfGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprIfStationsOnRing"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfReversionMode"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfProtectionWTR"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfProtectionFastTimer"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfProtectionSlowTimer"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfAtdTimer"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfKeepaliveTimeout"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfFairnessAggressive"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfPtqSize"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfStqSize"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfSTQFullThreshold"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfIdleThreshold"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfSesThreshold"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfWrapConfig"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfJumboFramePreferred"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfMacOperModes"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfRingOperModes"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfCurrentStatus"))
)
if mibBuilder.loadTexts:
    rprIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprIfGroup.setDescription("Collection of objects needed for RPR MAC configuration.")

rprIfGroupOpt = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 2)
)
rprIfGroupOpt.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprIfLastChange"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfChanges"))
)
if mibBuilder.loadTexts:
    rprIfGroupOpt.setStatus("current")
if mibBuilder.loadTexts:
    rprIfGroupOpt.setDescription("Collection of objects for RPR MAC.")

rprIfStatsControlGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 3)
)
rprIfStatsControlGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprIfStatsControlPeriodClear"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfStatsControlCountPointClear"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfStatsControlIntervalClear"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfStatsControlCommitClear"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfStatsControlTimeElapsed"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfStatsControlValidIntervals"))
)
if mibBuilder.loadTexts:
    rprIfStatsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprIfStatsControlGroup.setDescription("Collection of objects needed for RPR MAC statistics management.")

rprSpanGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 4)
)
rprSpanGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanLowerLayerIfIndex"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanTotalRingletReservedRate"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentStatus"))
)
if mibBuilder.loadTexts:
    rprSpanGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanGroup.setDescription("Collection of objects needed for RPR Span configuration.")

rprSpanGroupOpt = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 5)
)
rprSpanGroupOpt.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanLastChange"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanChanges"))
)
if mibBuilder.loadTexts:
    rprSpanGroupOpt.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanGroupOpt.setDescription("Collection of objects for RPR Span.")

rprSpanProtectionGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 6)
)
rprSpanProtectionGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanProtectionNeighborValid"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanProtectionHoldOffTimer"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanProtectionCommand"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanProtectionCount"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanProtectionDuration"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanProtectionLastActivationTime"))
)
if mibBuilder.loadTexts:
    rprSpanProtectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanProtectionGroup.setDescription("Collection of objects needed for RPR Span Protection monitoring.")

rprTopoGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 7)
)
rprTopoGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprTopoImageSecMacAddress1"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageSecMacAddress2"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageStationIfIndex"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageStationName"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageInetAddressType"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageInetAddress"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageCapability"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageRinglet0Hops"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageRinglet0ReservedRate"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageRinglet1Hops"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageRinglet1ReservedRate"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageWestProtectionStatus"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageWestWeight"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageEastProtectionStatus"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageEastWeight"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoImageStatus"))
)
if mibBuilder.loadTexts:
    rprTopoGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprTopoGroup.setDescription("Collection of objects needed for RPR Topology discovery.")

rprFairnessGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 8)
)
rprFairnessGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprFairnessRingletWeight"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessReservedRate"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessMaxAllowed"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessAgeCoef"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessRampCoef"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessLpCoef"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessAdvertisementRatio"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessMcffReportCoef"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessActiveWeightsCoef"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessSTQHighThreshold"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessSTQMedThreshold"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessSTQLowThreshold"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessRateHighThreshold"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessRateLowThreshold"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessResetWaterMarks"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessSTQHighWaterMark"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessSTQLowWaterMark"))
)
if mibBuilder.loadTexts:
    rprFairnessGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessGroup.setDescription("Collection of objects needed for RPR Fairness configuration.")

rprFairnessGroupOpt = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 9)
)
rprFairnessGroupOpt.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprFairnessLastChange"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessChanges"))
)
if mibBuilder.loadTexts:
    rprFairnessGroupOpt.setStatus("current")
if mibBuilder.loadTexts:
    rprFairnessGroupOpt.setDescription("Collection of objects for RPR Fairness.")

rprOamGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 10)
)
rprOamGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprOamActionType"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamDestAddress"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamRequestRinglet"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamResponseRinglet"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamClassOfService"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamUserData"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamProtected"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamRequestCount"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamTimeout"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamControl"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamResponseCount"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamAvResponseTime"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamResponseStatus"))
)
if mibBuilder.loadTexts:
    rprOamGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprOamGroup.setDescription("Collection of objects needed for RPR OAM configuration.")

rprIfChangeSummaryGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 11)
)
rprIfChangeSummaryGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprIfChangeSummaryNumInterfaces"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfChangeSummaryIfLastChange"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfChangeSummaryIfChanges"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfChangeSummarySpanLastChange"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfChangeSummarySpanChanges"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfChangeSummaryFairnessLastChange"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfChangeSummaryFairnessChanges"))
)
if mibBuilder.loadTexts:
    rprIfChangeSummaryGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprIfChangeSummaryGroup.setDescription("Collection of objects summarizes changes on the RPR interfaces.")

rprSpanCurrentGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 12)
)
rprSpanCurrentGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentInMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentOutMcastClassCOctets"))
)
if mibBuilder.loadTexts:
    rprSpanCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanCurrentGroup.setDescription("Collection of objects counting MAC span current statistics.")

rprSpanIntervalGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 13)
)
rprSpanIntervalGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalValidData"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalTimeElapsed"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalStartTime"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalInMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalOutMcastClassCOctets"))
)
if mibBuilder.loadTexts:
    rprSpanIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanIntervalGroup.setDescription("Collection of objects counting MAC span intervals statistics.")

rprSpanDayGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 14)
)
rprSpanDayGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanDayInUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayInMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayOutMcastClassCOctets"))
)
if mibBuilder.loadTexts:
    rprSpanDayGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanDayGroup.setDescription("Collection of objects counting MAC span 24 hours statistics.")

rprSpanStatsGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 15)
)
rprSpanStatsGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInCtrlFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInOamEchoFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInOamFlushFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInOamOrgFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInTopoAtdFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInTopoChkSumFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsInTopoTpFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutCtrlFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutOamEchoFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutOamFlushFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutOamOrgFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutTopoAtdFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutTopoChkSumFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsOutTopoTpFrames"))
)
if mibBuilder.loadTexts:
    rprSpanStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprSpanStatsGroup.setDescription("Collection of objects counting MAC span total statistics.")

rprClientCurrentGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 16)
)
rprClientCurrentGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentInMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentOutMcastClassCOctets"))
)
if mibBuilder.loadTexts:
    rprClientCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprClientCurrentGroup.setDescription("Collection of objects counting MAC client interface current statistics.")

rprClientIntervalGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 17)
)
rprClientIntervalGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprClientIntervalValidData"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalTimeElapsed"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalInMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalOutMcastClassCOctets"))
)
if mibBuilder.loadTexts:
    rprClientIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprClientIntervalGroup.setDescription("Collection of objects counting MAC client interface intervals statistics.")

rprClientDayGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 18)
)
rprClientDayGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprClientDayInUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayInMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayOutMcastClassCOctets"))
)
if mibBuilder.loadTexts:
    rprClientDayGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprClientDayGroup.setDescription("Collection of objects counting MAC client interface 24 hours statistics.")

rprClientStatsGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 19)
)
rprClientStatsGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprClientStatsInUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsInBcastFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutUcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutUcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutUcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutUcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutUcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutUcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutUcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutUcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutMcastClassAFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutMcastClassAOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutMcastClassBCirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutMcastClassBCirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutMcastClassBEirFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutMcastClassBEirOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutMcastClassCFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutMcastClassCOctets"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsOutBcastFrames"))
)
if mibBuilder.loadTexts:
    rprClientStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprClientStatsGroup.setDescription("Collection of objects counting MAC client interface total statistics.")

rprErrorCurrentGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 20)
)
rprErrorCurrentGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentTtlExpFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentTooLongFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentTooShortFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentBadHecFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentBadFcsFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentSelfSrcUcastFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentPmdAbortFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentBadAddrFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentBadParityFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentContainedFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentScffErrors"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentErroredSeconds"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentSeverelyErroredSeconds"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorCurrentUnavailableSeconds"))
)
if mibBuilder.loadTexts:
    rprErrorCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprErrorCurrentGroup.setDescription("Collection of objects counting MAC span error current statistics.")

rprErrorIntervalGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 21)
)
rprErrorIntervalGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalValidData"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalTimeElapsed"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalTtlExpFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalTooLongFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalTooShortFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalBadHecFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalBadFcsFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalSelfSrcUcastFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalPmdAbortFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalBadAddrFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalBadParityFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalContainedFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalScffErrors"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalErroredSeconds"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalSeverelyErroredSeconds"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorIntervalUnavailableSeconds"))
)
if mibBuilder.loadTexts:
    rprErrorIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprErrorIntervalGroup.setDescription("Collection of objects counting MAC span error intervals statistics.")

rprErrorDayGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 22)
)
rprErrorDayGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayTtlExpFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayTooLongFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayTooShortFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayBadHecFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayBadFcsFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDaySelfSrcUcastFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayPmdAbortFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayBadAddrFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayBadParityFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayContainedFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayScffErrors"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayErroredSeconds"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDaySeverelyErroredSeconds"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorDayUnavailableSeconds"))
)
if mibBuilder.loadTexts:
    rprErrorDayGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprErrorDayGroup.setDescription("Collection of objects counting MAC span error 24 hours statistics.")

rprErrorStatsGroup = ObjectGroup(
    (1, 0, 8802, 17, 1, 1, 2, 1, 23)
)
rprErrorStatsGroup.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsTtlExpFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsTooLongFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsTooShortFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsBadHecFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsBadFcsFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsSelfSrcUcastFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsPmdAbortFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsBadAddrFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsBadParityFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsContainedFrames"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanErrorStatsScffErrors"))
)
if mibBuilder.loadTexts:
    rprErrorStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    rprErrorStatsGroup.setDescription("Collection of objects counting MAC span error total statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

rprModuleTotalStatsCompliance = ModuleCompliance(
    (1, 0, 8802, 17, 1, 1, 2, 2, 1)
)
rprModuleTotalStatsCompliance.setObjects(
      *(("IEEE-802DOT17-RPR-MIB", "rprIfGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanProtectionGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprTopoGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanStatsGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientStatsGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprErrorStatsGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfGroupOpt"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanGroupOpt"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfStatsControlGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprFairnessGroupOpt"),
        ("IEEE-802DOT17-RPR-MIB", "rprOamGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprIfChangeSummaryGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanCurrentGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanIntervalGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprSpanDayGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientCurrentGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientIntervalGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprClientDayGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprErrorCurrentGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprErrorIntervalGroup"),
        ("IEEE-802DOT17-RPR-MIB", "rprErrorDayGroup"))
)
if mibBuilder.loadTexts:
    rprModuleTotalStatsCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rprModuleTotalStatsCompliance.setDescription("The compliance statement for agent that support RPR operation with total statistics collections.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IEEE-802DOT17-RPR-MIB",
    **{"RprSpan": RprSpan,
       "RprProtectionStatus": RprProtectionStatus,
       "RprOamRinglet": RprOamRinglet,
       "ieee802dot17rprMIB": ieee802dot17rprMIB,
       "rprObjects": rprObjects,
       "rprGeneral": rprGeneral,
       "rprIfTable": rprIfTable,
       "rprIfEntry": rprIfEntry,
       "rprIfIndex": rprIfIndex,
       "rprIfStationsOnRing": rprIfStationsOnRing,
       "rprIfReversionMode": rprIfReversionMode,
       "rprIfProtectionWTR": rprIfProtectionWTR,
       "rprIfProtectionFastTimer": rprIfProtectionFastTimer,
       "rprIfProtectionSlowTimer": rprIfProtectionSlowTimer,
       "rprIfAtdTimer": rprIfAtdTimer,
       "rprIfKeepaliveTimeout": rprIfKeepaliveTimeout,
       "rprIfFairnessAggressive": rprIfFairnessAggressive,
       "rprIfPtqSize": rprIfPtqSize,
       "rprIfStqSize": rprIfStqSize,
       "rprIfSTQFullThreshold": rprIfSTQFullThreshold,
       "rprIfIdleThreshold": rprIfIdleThreshold,
       "rprIfSesThreshold": rprIfSesThreshold,
       "rprIfWrapConfig": rprIfWrapConfig,
       "rprIfJumboFramePreferred": rprIfJumboFramePreferred,
       "rprIfMacOperModes": rprIfMacOperModes,
       "rprIfRingOperModes": rprIfRingOperModes,
       "rprIfCurrentStatus": rprIfCurrentStatus,
       "rprIfLastChange": rprIfLastChange,
       "rprIfChanges": rprIfChanges,
       "rprIfStatsControlTable": rprIfStatsControlTable,
       "rprIfStatsControlEntry": rprIfStatsControlEntry,
       "rprIfStatsControlIfIndex": rprIfStatsControlIfIndex,
       "rprIfStatsControlPeriodClear": rprIfStatsControlPeriodClear,
       "rprIfStatsControlCountPointClear": rprIfStatsControlCountPointClear,
       "rprIfStatsControlIntervalClear": rprIfStatsControlIntervalClear,
       "rprIfStatsControlCommitClear": rprIfStatsControlCommitClear,
       "rprIfStatsControlTimeElapsed": rprIfStatsControlTimeElapsed,
       "rprIfStatsControlValidIntervals": rprIfStatsControlValidIntervals,
       "rprSpanTable": rprSpanTable,
       "rprSpanEntry": rprSpanEntry,
       "rprSpanIfIndex": rprSpanIfIndex,
       "rprSpanId": rprSpanId,
       "rprSpanLowerLayerIfIndex": rprSpanLowerLayerIfIndex,
       "rprSpanTotalRingletReservedRate": rprSpanTotalRingletReservedRate,
       "rprSpanCurrentStatus": rprSpanCurrentStatus,
       "rprSpanLastChange": rprSpanLastChange,
       "rprSpanChanges": rprSpanChanges,
       "rprSpanProtectionTable": rprSpanProtectionTable,
       "rprSpanProtectionEntry": rprSpanProtectionEntry,
       "rprSpanProtectionIfIndex": rprSpanProtectionIfIndex,
       "rprSpanProtectionSpan": rprSpanProtectionSpan,
       "rprSpanProtectionNeighborValid": rprSpanProtectionNeighborValid,
       "rprSpanProtectionHoldOffTimer": rprSpanProtectionHoldOffTimer,
       "rprSpanProtectionCommand": rprSpanProtectionCommand,
       "rprSpanProtectionCount": rprSpanProtectionCount,
       "rprSpanProtectionDuration": rprSpanProtectionDuration,
       "rprSpanProtectionLastActivationTime": rprSpanProtectionLastActivationTime,
       "rprIfChangeSummaryObject": rprIfChangeSummaryObject,
       "rprIfChangeSummaryNumInterfaces": rprIfChangeSummaryNumInterfaces,
       "rprIfChangeSummaryIfLastChange": rprIfChangeSummaryIfLastChange,
       "rprIfChangeSummaryIfChanges": rprIfChangeSummaryIfChanges,
       "rprIfChangeSummarySpanLastChange": rprIfChangeSummarySpanLastChange,
       "rprIfChangeSummarySpanChanges": rprIfChangeSummarySpanChanges,
       "rprIfChangeSummaryFairnessLastChange": rprIfChangeSummaryFairnessLastChange,
       "rprIfChangeSummaryFairnessChanges": rprIfChangeSummaryFairnessChanges,
       "rprProtocols": rprProtocols,
       "rprTopoImageTable": rprTopoImageTable,
       "rprTopoImageEntry": rprTopoImageEntry,
       "rprTopoImageIfIndex": rprTopoImageIfIndex,
       "rprTopoImageMacAddress": rprTopoImageMacAddress,
       "rprTopoImageSecMacAddress1": rprTopoImageSecMacAddress1,
       "rprTopoImageSecMacAddress2": rprTopoImageSecMacAddress2,
       "rprTopoImageStationIfIndex": rprTopoImageStationIfIndex,
       "rprTopoImageStationName": rprTopoImageStationName,
       "rprTopoImageInetAddressType": rprTopoImageInetAddressType,
       "rprTopoImageInetAddress": rprTopoImageInetAddress,
       "rprTopoImageCapability": rprTopoImageCapability,
       "rprTopoImageRinglet0Hops": rprTopoImageRinglet0Hops,
       "rprTopoImageRinglet0ReservedRate": rprTopoImageRinglet0ReservedRate,
       "rprTopoImageRinglet1Hops": rprTopoImageRinglet1Hops,
       "rprTopoImageRinglet1ReservedRate": rprTopoImageRinglet1ReservedRate,
       "rprTopoImageWestProtectionStatus": rprTopoImageWestProtectionStatus,
       "rprTopoImageWestWeight": rprTopoImageWestWeight,
       "rprTopoImageEastProtectionStatus": rprTopoImageEastProtectionStatus,
       "rprTopoImageEastWeight": rprTopoImageEastWeight,
       "rprTopoImageStatus": rprTopoImageStatus,
       "rprFairnessTable": rprFairnessTable,
       "rprFairnessEntry": rprFairnessEntry,
       "rprFairnessIfIndex": rprFairnessIfIndex,
       "rprFairnessRinglet": rprFairnessRinglet,
       "rprFairnessRingletWeight": rprFairnessRingletWeight,
       "rprFairnessReservedRate": rprFairnessReservedRate,
       "rprFairnessMaxAllowed": rprFairnessMaxAllowed,
       "rprFairnessAgeCoef": rprFairnessAgeCoef,
       "rprFairnessRampCoef": rprFairnessRampCoef,
       "rprFairnessLpCoef": rprFairnessLpCoef,
       "rprFairnessAdvertisementRatio": rprFairnessAdvertisementRatio,
       "rprFairnessMcffReportCoef": rprFairnessMcffReportCoef,
       "rprFairnessActiveWeightsCoef": rprFairnessActiveWeightsCoef,
       "rprFairnessSTQHighThreshold": rprFairnessSTQHighThreshold,
       "rprFairnessSTQMedThreshold": rprFairnessSTQMedThreshold,
       "rprFairnessSTQLowThreshold": rprFairnessSTQLowThreshold,
       "rprFairnessRateHighThreshold": rprFairnessRateHighThreshold,
       "rprFairnessRateLowThreshold": rprFairnessRateLowThreshold,
       "rprFairnessResetWaterMarks": rprFairnessResetWaterMarks,
       "rprFairnessSTQHighWaterMark": rprFairnessSTQHighWaterMark,
       "rprFairnessSTQLowWaterMark": rprFairnessSTQLowWaterMark,
       "rprFairnessLastChange": rprFairnessLastChange,
       "rprFairnessChanges": rprFairnessChanges,
       "rprOamTable": rprOamTable,
       "rprOamEntry": rprOamEntry,
       "rprOamIfIndex": rprOamIfIndex,
       "rprOamActionType": rprOamActionType,
       "rprOamDestAddress": rprOamDestAddress,
       "rprOamRequestRinglet": rprOamRequestRinglet,
       "rprOamResponseRinglet": rprOamResponseRinglet,
       "rprOamClassOfService": rprOamClassOfService,
       "rprOamUserData": rprOamUserData,
       "rprOamProtected": rprOamProtected,
       "rprOamRequestCount": rprOamRequestCount,
       "rprOamTimeout": rprOamTimeout,
       "rprOamControl": rprOamControl,
       "rprOamResponseCount": rprOamResponseCount,
       "rprOamAvResponseTime": rprOamAvResponseTime,
       "rprOamResponseStatus": rprOamResponseStatus,
       "rprSpanCounters": rprSpanCounters,
       "rprSpanCountersCurrentTable": rprSpanCountersCurrentTable,
       "rprSpanCountersCurrentEntry": rprSpanCountersCurrentEntry,
       "rprSpanCurrentIfIndex": rprSpanCurrentIfIndex,
       "rprSpanCurrentSpan": rprSpanCurrentSpan,
       "rprSpanCurrentInUcastClassAFrames": rprSpanCurrentInUcastClassAFrames,
       "rprSpanCurrentInUcastClassAOctets": rprSpanCurrentInUcastClassAOctets,
       "rprSpanCurrentInUcastClassBCirFrames": rprSpanCurrentInUcastClassBCirFrames,
       "rprSpanCurrentInUcastClassBCirOctets": rprSpanCurrentInUcastClassBCirOctets,
       "rprSpanCurrentInUcastClassBEirFrames": rprSpanCurrentInUcastClassBEirFrames,
       "rprSpanCurrentInUcastClassBEirOctets": rprSpanCurrentInUcastClassBEirOctets,
       "rprSpanCurrentInUcastClassCFrames": rprSpanCurrentInUcastClassCFrames,
       "rprSpanCurrentInUcastClassCOctets": rprSpanCurrentInUcastClassCOctets,
       "rprSpanCurrentInMcastClassAFrames": rprSpanCurrentInMcastClassAFrames,
       "rprSpanCurrentInMcastClassAOctets": rprSpanCurrentInMcastClassAOctets,
       "rprSpanCurrentInMcastClassBCirFrames": rprSpanCurrentInMcastClassBCirFrames,
       "rprSpanCurrentInMcastClassBCirOctets": rprSpanCurrentInMcastClassBCirOctets,
       "rprSpanCurrentInMcastClassBEirFrames": rprSpanCurrentInMcastClassBEirFrames,
       "rprSpanCurrentInMcastClassBEirOctets": rprSpanCurrentInMcastClassBEirOctets,
       "rprSpanCurrentInMcastClassCFrames": rprSpanCurrentInMcastClassCFrames,
       "rprSpanCurrentInMcastClassCOctets": rprSpanCurrentInMcastClassCOctets,
       "rprSpanCurrentOutUcastClassAFrames": rprSpanCurrentOutUcastClassAFrames,
       "rprSpanCurrentOutUcastClassAOctets": rprSpanCurrentOutUcastClassAOctets,
       "rprSpanCurrentOutUcastClassBCirFrames": rprSpanCurrentOutUcastClassBCirFrames,
       "rprSpanCurrentOutUcastClassBCirOctets": rprSpanCurrentOutUcastClassBCirOctets,
       "rprSpanCurrentOutUcastClassBEirFrames": rprSpanCurrentOutUcastClassBEirFrames,
       "rprSpanCurrentOutUcastClassBEirOctets": rprSpanCurrentOutUcastClassBEirOctets,
       "rprSpanCurrentOutUcastClassCFrames": rprSpanCurrentOutUcastClassCFrames,
       "rprSpanCurrentOutUcastClassCOctets": rprSpanCurrentOutUcastClassCOctets,
       "rprSpanCurrentOutMcastClassAFrames": rprSpanCurrentOutMcastClassAFrames,
       "rprSpanCurrentOutMcastClassAOctets": rprSpanCurrentOutMcastClassAOctets,
       "rprSpanCurrentOutMcastClassBCirFrames": rprSpanCurrentOutMcastClassBCirFrames,
       "rprSpanCurrentOutMcastClassBCirOctets": rprSpanCurrentOutMcastClassBCirOctets,
       "rprSpanCurrentOutMcastClassBEirFrames": rprSpanCurrentOutMcastClassBEirFrames,
       "rprSpanCurrentOutMcastClassBEirOctets": rprSpanCurrentOutMcastClassBEirOctets,
       "rprSpanCurrentOutMcastClassCFrames": rprSpanCurrentOutMcastClassCFrames,
       "rprSpanCurrentOutMcastClassCOctets": rprSpanCurrentOutMcastClassCOctets,
       "rprSpanCountersIntervalTable": rprSpanCountersIntervalTable,
       "rprSpanCountersIntervalEntry": rprSpanCountersIntervalEntry,
       "rprSpanIntervalIfIndex": rprSpanIntervalIfIndex,
       "rprSpanIntervalSpan": rprSpanIntervalSpan,
       "rprSpanIntervalNumber": rprSpanIntervalNumber,
       "rprSpanIntervalValidData": rprSpanIntervalValidData,
       "rprSpanIntervalTimeElapsed": rprSpanIntervalTimeElapsed,
       "rprSpanIntervalStartTime": rprSpanIntervalStartTime,
       "rprSpanIntervalInUcastClassAFrames": rprSpanIntervalInUcastClassAFrames,
       "rprSpanIntervalInUcastClassAOctets": rprSpanIntervalInUcastClassAOctets,
       "rprSpanIntervalInUcastClassBCirFrames": rprSpanIntervalInUcastClassBCirFrames,
       "rprSpanIntervalInUcastClassBCirOctets": rprSpanIntervalInUcastClassBCirOctets,
       "rprSpanIntervalInUcastClassBEirFrames": rprSpanIntervalInUcastClassBEirFrames,
       "rprSpanIntervalInUcastClassBEirOctets": rprSpanIntervalInUcastClassBEirOctets,
       "rprSpanIntervalInUcastClassCFrames": rprSpanIntervalInUcastClassCFrames,
       "rprSpanIntervalInUcastClassCOctets": rprSpanIntervalInUcastClassCOctets,
       "rprSpanIntervalInMcastClassAFrames": rprSpanIntervalInMcastClassAFrames,
       "rprSpanIntervalInMcastClassAOctets": rprSpanIntervalInMcastClassAOctets,
       "rprSpanIntervalInMcastClassBCirFrames": rprSpanIntervalInMcastClassBCirFrames,
       "rprSpanIntervalInMcastClassBCirOctets": rprSpanIntervalInMcastClassBCirOctets,
       "rprSpanIntervalInMcastClassBEirFrames": rprSpanIntervalInMcastClassBEirFrames,
       "rprSpanIntervalInMcastClassBEirOctets": rprSpanIntervalInMcastClassBEirOctets,
       "rprSpanIntervalInMcastClassCFrames": rprSpanIntervalInMcastClassCFrames,
       "rprSpanIntervalInMcastClassCOctets": rprSpanIntervalInMcastClassCOctets,
       "rprSpanIntervalOutUcastClassAFrames": rprSpanIntervalOutUcastClassAFrames,
       "rprSpanIntervalOutUcastClassAOctets": rprSpanIntervalOutUcastClassAOctets,
       "rprSpanIntervalOutUcastClassBCirFrames": rprSpanIntervalOutUcastClassBCirFrames,
       "rprSpanIntervalOutUcastClassBCirOctets": rprSpanIntervalOutUcastClassBCirOctets,
       "rprSpanIntervalOutUcastClassBEirFrames": rprSpanIntervalOutUcastClassBEirFrames,
       "rprSpanIntervalOutUcastClassBEirOctets": rprSpanIntervalOutUcastClassBEirOctets,
       "rprSpanIntervalOutUcastClassCFrames": rprSpanIntervalOutUcastClassCFrames,
       "rprSpanIntervalOutUcastClassCOctets": rprSpanIntervalOutUcastClassCOctets,
       "rprSpanIntervalOutMcastClassAFrames": rprSpanIntervalOutMcastClassAFrames,
       "rprSpanIntervalOutMcastClassAOctets": rprSpanIntervalOutMcastClassAOctets,
       "rprSpanIntervalOutMcastClassBCirFrames": rprSpanIntervalOutMcastClassBCirFrames,
       "rprSpanIntervalOutMcastClassBCirOctets": rprSpanIntervalOutMcastClassBCirOctets,
       "rprSpanIntervalOutMcastClassBEirFrames": rprSpanIntervalOutMcastClassBEirFrames,
       "rprSpanIntervalOutMcastClassBEirOctets": rprSpanIntervalOutMcastClassBEirOctets,
       "rprSpanIntervalOutMcastClassCFrames": rprSpanIntervalOutMcastClassCFrames,
       "rprSpanIntervalOutMcastClassCOctets": rprSpanIntervalOutMcastClassCOctets,
       "rprSpanCountersDayTable": rprSpanCountersDayTable,
       "rprSpanCountersDayEntry": rprSpanCountersDayEntry,
       "rprSpanDayIfIndex": rprSpanDayIfIndex,
       "rprSpanDaySpan": rprSpanDaySpan,
       "rprSpanDayInUcastClassAFrames": rprSpanDayInUcastClassAFrames,
       "rprSpanDayInUcastClassAOctets": rprSpanDayInUcastClassAOctets,
       "rprSpanDayInUcastClassBCirFrames": rprSpanDayInUcastClassBCirFrames,
       "rprSpanDayInUcastClassBCirOctets": rprSpanDayInUcastClassBCirOctets,
       "rprSpanDayInUcastClassBEirFrames": rprSpanDayInUcastClassBEirFrames,
       "rprSpanDayInUcastClassBEirOctets": rprSpanDayInUcastClassBEirOctets,
       "rprSpanDayInUcastClassCFrames": rprSpanDayInUcastClassCFrames,
       "rprSpanDayInUcastClassCOctets": rprSpanDayInUcastClassCOctets,
       "rprSpanDayInMcastClassAFrames": rprSpanDayInMcastClassAFrames,
       "rprSpanDayInMcastClassAOctets": rprSpanDayInMcastClassAOctets,
       "rprSpanDayInMcastClassBCirFrames": rprSpanDayInMcastClassBCirFrames,
       "rprSpanDayInMcastClassBCirOctets": rprSpanDayInMcastClassBCirOctets,
       "rprSpanDayInMcastClassBEirFrames": rprSpanDayInMcastClassBEirFrames,
       "rprSpanDayInMcastClassBEirOctets": rprSpanDayInMcastClassBEirOctets,
       "rprSpanDayInMcastClassCFrames": rprSpanDayInMcastClassCFrames,
       "rprSpanDayInMcastClassCOctets": rprSpanDayInMcastClassCOctets,
       "rprSpanDayOutUcastClassAFrames": rprSpanDayOutUcastClassAFrames,
       "rprSpanDayOutUcastClassAOctets": rprSpanDayOutUcastClassAOctets,
       "rprSpanDayOutUcastClassBCirFrames": rprSpanDayOutUcastClassBCirFrames,
       "rprSpanDayOutUcastClassBCirOctets": rprSpanDayOutUcastClassBCirOctets,
       "rprSpanDayOutUcastClassBEirFrames": rprSpanDayOutUcastClassBEirFrames,
       "rprSpanDayOutUcastClassBEirOctets": rprSpanDayOutUcastClassBEirOctets,
       "rprSpanDayOutUcastClassCFrames": rprSpanDayOutUcastClassCFrames,
       "rprSpanDayOutUcastClassCOctets": rprSpanDayOutUcastClassCOctets,
       "rprSpanDayOutMcastClassAFrames": rprSpanDayOutMcastClassAFrames,
       "rprSpanDayOutMcastClassAOctets": rprSpanDayOutMcastClassAOctets,
       "rprSpanDayOutMcastClassBCirFrames": rprSpanDayOutMcastClassBCirFrames,
       "rprSpanDayOutMcastClassBCirOctets": rprSpanDayOutMcastClassBCirOctets,
       "rprSpanDayOutMcastClassBEirFrames": rprSpanDayOutMcastClassBEirFrames,
       "rprSpanDayOutMcastClassBEirOctets": rprSpanDayOutMcastClassBEirOctets,
       "rprSpanDayOutMcastClassCFrames": rprSpanDayOutMcastClassCFrames,
       "rprSpanDayOutMcastClassCOctets": rprSpanDayOutMcastClassCOctets,
       "rprSpanCountersStatsTable": rprSpanCountersStatsTable,
       "rprSpanCountersStatsEntry": rprSpanCountersStatsEntry,
       "rprSpanStatsIfIndex": rprSpanStatsIfIndex,
       "rprSpanStatsSpan": rprSpanStatsSpan,
       "rprSpanStatsInUcastClassAFrames": rprSpanStatsInUcastClassAFrames,
       "rprSpanStatsInUcastClassAOctets": rprSpanStatsInUcastClassAOctets,
       "rprSpanStatsInUcastClassBCirFrames": rprSpanStatsInUcastClassBCirFrames,
       "rprSpanStatsInUcastClassBCirOctets": rprSpanStatsInUcastClassBCirOctets,
       "rprSpanStatsInUcastClassBEirFrames": rprSpanStatsInUcastClassBEirFrames,
       "rprSpanStatsInUcastClassBEirOctets": rprSpanStatsInUcastClassBEirOctets,
       "rprSpanStatsInUcastClassCFrames": rprSpanStatsInUcastClassCFrames,
       "rprSpanStatsInUcastClassCOctets": rprSpanStatsInUcastClassCOctets,
       "rprSpanStatsInMcastClassAFrames": rprSpanStatsInMcastClassAFrames,
       "rprSpanStatsInMcastClassAOctets": rprSpanStatsInMcastClassAOctets,
       "rprSpanStatsInMcastClassBCirFrames": rprSpanStatsInMcastClassBCirFrames,
       "rprSpanStatsInMcastClassBCirOctets": rprSpanStatsInMcastClassBCirOctets,
       "rprSpanStatsInMcastClassBEirFrames": rprSpanStatsInMcastClassBEirFrames,
       "rprSpanStatsInMcastClassBEirOctets": rprSpanStatsInMcastClassBEirOctets,
       "rprSpanStatsInMcastClassCFrames": rprSpanStatsInMcastClassCFrames,
       "rprSpanStatsInMcastClassCOctets": rprSpanStatsInMcastClassCOctets,
       "rprSpanStatsInCtrlFrames": rprSpanStatsInCtrlFrames,
       "rprSpanStatsInOamEchoFrames": rprSpanStatsInOamEchoFrames,
       "rprSpanStatsInOamFlushFrames": rprSpanStatsInOamFlushFrames,
       "rprSpanStatsInOamOrgFrames": rprSpanStatsInOamOrgFrames,
       "rprSpanStatsInTopoAtdFrames": rprSpanStatsInTopoAtdFrames,
       "rprSpanStatsInTopoChkSumFrames": rprSpanStatsInTopoChkSumFrames,
       "rprSpanStatsInTopoTpFrames": rprSpanStatsInTopoTpFrames,
       "rprSpanStatsOutUcastClassAFrames": rprSpanStatsOutUcastClassAFrames,
       "rprSpanStatsOutUcastClassAOctets": rprSpanStatsOutUcastClassAOctets,
       "rprSpanStatsOutUcastClassBCirFrames": rprSpanStatsOutUcastClassBCirFrames,
       "rprSpanStatsOutUcastClassBCirOctets": rprSpanStatsOutUcastClassBCirOctets,
       "rprSpanStatsOutUcastClassBEirFrames": rprSpanStatsOutUcastClassBEirFrames,
       "rprSpanStatsOutUcastClassBEirOctets": rprSpanStatsOutUcastClassBEirOctets,
       "rprSpanStatsOutUcastClassCFrames": rprSpanStatsOutUcastClassCFrames,
       "rprSpanStatsOutUcastClassCOctets": rprSpanStatsOutUcastClassCOctets,
       "rprSpanStatsOutMcastClassAFrames": rprSpanStatsOutMcastClassAFrames,
       "rprSpanStatsOutMcastClassAOctets": rprSpanStatsOutMcastClassAOctets,
       "rprSpanStatsOutMcastClassBCirFrames": rprSpanStatsOutMcastClassBCirFrames,
       "rprSpanStatsOutMcastClassBCirOctets": rprSpanStatsOutMcastClassBCirOctets,
       "rprSpanStatsOutMcastClassBEirFrames": rprSpanStatsOutMcastClassBEirFrames,
       "rprSpanStatsOutMcastClassBEirOctets": rprSpanStatsOutMcastClassBEirOctets,
       "rprSpanStatsOutMcastClassCFrames": rprSpanStatsOutMcastClassCFrames,
       "rprSpanStatsOutMcastClassCOctets": rprSpanStatsOutMcastClassCOctets,
       "rprSpanStatsOutCtrlFrames": rprSpanStatsOutCtrlFrames,
       "rprSpanStatsOutOamEchoFrames": rprSpanStatsOutOamEchoFrames,
       "rprSpanStatsOutOamFlushFrames": rprSpanStatsOutOamFlushFrames,
       "rprSpanStatsOutOamOrgFrames": rprSpanStatsOutOamOrgFrames,
       "rprSpanStatsOutTopoAtdFrames": rprSpanStatsOutTopoAtdFrames,
       "rprSpanStatsOutTopoChkSumFrames": rprSpanStatsOutTopoChkSumFrames,
       "rprSpanStatsOutTopoTpFrames": rprSpanStatsOutTopoTpFrames,
       "rprClientCounters": rprClientCounters,
       "rprClientCountersCurrentTable": rprClientCountersCurrentTable,
       "rprClientCountersCurrentEntry": rprClientCountersCurrentEntry,
       "rprClientCurrentIfIndex": rprClientCurrentIfIndex,
       "rprClientCurrentInUcastClassAFrames": rprClientCurrentInUcastClassAFrames,
       "rprClientCurrentInUcastClassAOctets": rprClientCurrentInUcastClassAOctets,
       "rprClientCurrentInUcastClassBCirFrames": rprClientCurrentInUcastClassBCirFrames,
       "rprClientCurrentInUcastClassBCirOctets": rprClientCurrentInUcastClassBCirOctets,
       "rprClientCurrentInUcastClassBEirFrames": rprClientCurrentInUcastClassBEirFrames,
       "rprClientCurrentInUcastClassBEirOctets": rprClientCurrentInUcastClassBEirOctets,
       "rprClientCurrentInUcastClassCFrames": rprClientCurrentInUcastClassCFrames,
       "rprClientCurrentInUcastClassCOctets": rprClientCurrentInUcastClassCOctets,
       "rprClientCurrentInMcastClassAFrames": rprClientCurrentInMcastClassAFrames,
       "rprClientCurrentInMcastClassAOctets": rprClientCurrentInMcastClassAOctets,
       "rprClientCurrentInMcastClassBCirFrames": rprClientCurrentInMcastClassBCirFrames,
       "rprClientCurrentInMcastClassBCirOctets": rprClientCurrentInMcastClassBCirOctets,
       "rprClientCurrentInMcastClassBEirFrames": rprClientCurrentInMcastClassBEirFrames,
       "rprClientCurrentInMcastClassBEirOctets": rprClientCurrentInMcastClassBEirOctets,
       "rprClientCurrentInMcastClassCFrames": rprClientCurrentInMcastClassCFrames,
       "rprClientCurrentInMcastClassCOctets": rprClientCurrentInMcastClassCOctets,
       "rprClientCurrentOutUcastClassAFrames": rprClientCurrentOutUcastClassAFrames,
       "rprClientCurrentOutUcastClassAOctets": rprClientCurrentOutUcastClassAOctets,
       "rprClientCurrentOutUcastClassBCirFrames": rprClientCurrentOutUcastClassBCirFrames,
       "rprClientCurrentOutUcastClassBCirOctets": rprClientCurrentOutUcastClassBCirOctets,
       "rprClientCurrentOutUcastClassBEirFrames": rprClientCurrentOutUcastClassBEirFrames,
       "rprClientCurrentOutUcastClassBEirOctets": rprClientCurrentOutUcastClassBEirOctets,
       "rprClientCurrentOutUcastClassCFrames": rprClientCurrentOutUcastClassCFrames,
       "rprClientCurrentOutUcastClassCOctets": rprClientCurrentOutUcastClassCOctets,
       "rprClientCurrentOutMcastClassAFrames": rprClientCurrentOutMcastClassAFrames,
       "rprClientCurrentOutMcastClassAOctets": rprClientCurrentOutMcastClassAOctets,
       "rprClientCurrentOutMcastClassBCirFrames": rprClientCurrentOutMcastClassBCirFrames,
       "rprClientCurrentOutMcastClassBCirOctets": rprClientCurrentOutMcastClassBCirOctets,
       "rprClientCurrentOutMcastClassBEirFrames": rprClientCurrentOutMcastClassBEirFrames,
       "rprClientCurrentOutMcastClassBEirOctets": rprClientCurrentOutMcastClassBEirOctets,
       "rprClientCurrentOutMcastClassCFrames": rprClientCurrentOutMcastClassCFrames,
       "rprClientCurrentOutMcastClassCOctets": rprClientCurrentOutMcastClassCOctets,
       "rprClientCountersIntervalTable": rprClientCountersIntervalTable,
       "rprClientCountersIntervalEntry": rprClientCountersIntervalEntry,
       "rprClientIntervalIfIndex": rprClientIntervalIfIndex,
       "rprClientIntervalNumber": rprClientIntervalNumber,
       "rprClientIntervalValidData": rprClientIntervalValidData,
       "rprClientIntervalTimeElapsed": rprClientIntervalTimeElapsed,
       "rprClientIntervalInUcastClassAFrames": rprClientIntervalInUcastClassAFrames,
       "rprClientIntervalInUcastClassAOctets": rprClientIntervalInUcastClassAOctets,
       "rprClientIntervalInUcastClassBCirFrames": rprClientIntervalInUcastClassBCirFrames,
       "rprClientIntervalInUcastClassBCirOctets": rprClientIntervalInUcastClassBCirOctets,
       "rprClientIntervalInUcastClassBEirFrames": rprClientIntervalInUcastClassBEirFrames,
       "rprClientIntervalInUcastClassBEirOctets": rprClientIntervalInUcastClassBEirOctets,
       "rprClientIntervalInUcastClassCFrames": rprClientIntervalInUcastClassCFrames,
       "rprClientIntervalInUcastClassCOctets": rprClientIntervalInUcastClassCOctets,
       "rprClientIntervalInMcastClassAFrames": rprClientIntervalInMcastClassAFrames,
       "rprClientIntervalInMcastClassAOctets": rprClientIntervalInMcastClassAOctets,
       "rprClientIntervalInMcastClassBCirFrames": rprClientIntervalInMcastClassBCirFrames,
       "rprClientIntervalInMcastClassBCirOctets": rprClientIntervalInMcastClassBCirOctets,
       "rprClientIntervalInMcastClassBEirFrames": rprClientIntervalInMcastClassBEirFrames,
       "rprClientIntervalInMcastClassBEirOctets": rprClientIntervalInMcastClassBEirOctets,
       "rprClientIntervalInMcastClassCFrames": rprClientIntervalInMcastClassCFrames,
       "rprClientIntervalInMcastClassCOctets": rprClientIntervalInMcastClassCOctets,
       "rprClientIntervalOutUcastClassAFrames": rprClientIntervalOutUcastClassAFrames,
       "rprClientIntervalOutUcastClassAOctets": rprClientIntervalOutUcastClassAOctets,
       "rprClientIntervalOutUcastClassBCirFrames": rprClientIntervalOutUcastClassBCirFrames,
       "rprClientIntervalOutUcastClassBCirOctets": rprClientIntervalOutUcastClassBCirOctets,
       "rprClientIntervalOutUcastClassBEirFrames": rprClientIntervalOutUcastClassBEirFrames,
       "rprClientIntervalOutUcastClassBEirOctets": rprClientIntervalOutUcastClassBEirOctets,
       "rprClientIntervalOutUcastClassCFrames": rprClientIntervalOutUcastClassCFrames,
       "rprClientIntervalOutUcastClassCOctets": rprClientIntervalOutUcastClassCOctets,
       "rprClientIntervalOutMcastClassAFrames": rprClientIntervalOutMcastClassAFrames,
       "rprClientIntervalOutMcastClassAOctets": rprClientIntervalOutMcastClassAOctets,
       "rprClientIntervalOutMcastClassBCirFrames": rprClientIntervalOutMcastClassBCirFrames,
       "rprClientIntervalOutMcastClassBCirOctets": rprClientIntervalOutMcastClassBCirOctets,
       "rprClientIntervalOutMcastClassBEirFrames": rprClientIntervalOutMcastClassBEirFrames,
       "rprClientIntervalOutMcastClassBEirOctets": rprClientIntervalOutMcastClassBEirOctets,
       "rprClientIntervalOutMcastClassCFrames": rprClientIntervalOutMcastClassCFrames,
       "rprClientIntervalOutMcastClassCOctets": rprClientIntervalOutMcastClassCOctets,
       "rprClientCountersDayTable": rprClientCountersDayTable,
       "rprClientCountersDayEntry": rprClientCountersDayEntry,
       "rprClientDayIfIndex": rprClientDayIfIndex,
       "rprClientDayInUcastClassAFrames": rprClientDayInUcastClassAFrames,
       "rprClientDayInUcastClassAOctets": rprClientDayInUcastClassAOctets,
       "rprClientDayInUcastClassBCirFrames": rprClientDayInUcastClassBCirFrames,
       "rprClientDayInUcastClassBCirOctets": rprClientDayInUcastClassBCirOctets,
       "rprClientDayInUcastClassBEirFrames": rprClientDayInUcastClassBEirFrames,
       "rprClientDayInUcastClassBEirOctets": rprClientDayInUcastClassBEirOctets,
       "rprClientDayInUcastClassCFrames": rprClientDayInUcastClassCFrames,
       "rprClientDayInUcastClassCOctets": rprClientDayInUcastClassCOctets,
       "rprClientDayInMcastClassAFrames": rprClientDayInMcastClassAFrames,
       "rprClientDayInMcastClassAOctets": rprClientDayInMcastClassAOctets,
       "rprClientDayInMcastClassBCirFrames": rprClientDayInMcastClassBCirFrames,
       "rprClientDayInMcastClassBCirOctets": rprClientDayInMcastClassBCirOctets,
       "rprClientDayInMcastClassBEirFrames": rprClientDayInMcastClassBEirFrames,
       "rprClientDayInMcastClassBEirOctets": rprClientDayInMcastClassBEirOctets,
       "rprClientDayInMcastClassCFrames": rprClientDayInMcastClassCFrames,
       "rprClientDayInMcastClassCOctets": rprClientDayInMcastClassCOctets,
       "rprClientDayOutUcastClassAFrames": rprClientDayOutUcastClassAFrames,
       "rprClientDayOutUcastClassAOctets": rprClientDayOutUcastClassAOctets,
       "rprClientDayOutUcastClassBCirFrames": rprClientDayOutUcastClassBCirFrames,
       "rprClientDayOutUcastClassBCirOctets": rprClientDayOutUcastClassBCirOctets,
       "rprClientDayOutUcastClassBEirFrames": rprClientDayOutUcastClassBEirFrames,
       "rprClientDayOutUcastClassBEirOctets": rprClientDayOutUcastClassBEirOctets,
       "rprClientDayOutUcastClassCFrames": rprClientDayOutUcastClassCFrames,
       "rprClientDayOutUcastClassCOctets": rprClientDayOutUcastClassCOctets,
       "rprClientDayOutMcastClassAFrames": rprClientDayOutMcastClassAFrames,
       "rprClientDayOutMcastClassAOctets": rprClientDayOutMcastClassAOctets,
       "rprClientDayOutMcastClassBCirFrames": rprClientDayOutMcastClassBCirFrames,
       "rprClientDayOutMcastClassBCirOctets": rprClientDayOutMcastClassBCirOctets,
       "rprClientDayOutMcastClassBEirFrames": rprClientDayOutMcastClassBEirFrames,
       "rprClientDayOutMcastClassBEirOctets": rprClientDayOutMcastClassBEirOctets,
       "rprClientDayOutMcastClassCFrames": rprClientDayOutMcastClassCFrames,
       "rprClientDayOutMcastClassCOctets": rprClientDayOutMcastClassCOctets,
       "rprClientCountersStatsTable": rprClientCountersStatsTable,
       "rprClientCountersStatsEntry": rprClientCountersStatsEntry,
       "rprClientStatsIfIndex": rprClientStatsIfIndex,
       "rprClientStatsInUcastClassAFrames": rprClientStatsInUcastClassAFrames,
       "rprClientStatsInUcastClassAOctets": rprClientStatsInUcastClassAOctets,
       "rprClientStatsInUcastClassBCirFrames": rprClientStatsInUcastClassBCirFrames,
       "rprClientStatsInUcastClassBCirOctets": rprClientStatsInUcastClassBCirOctets,
       "rprClientStatsInUcastClassBEirFrames": rprClientStatsInUcastClassBEirFrames,
       "rprClientStatsInUcastClassBEirOctets": rprClientStatsInUcastClassBEirOctets,
       "rprClientStatsInUcastClassCFrames": rprClientStatsInUcastClassCFrames,
       "rprClientStatsInUcastClassCOctets": rprClientStatsInUcastClassCOctets,
       "rprClientStatsInMcastClassAFrames": rprClientStatsInMcastClassAFrames,
       "rprClientStatsInMcastClassAOctets": rprClientStatsInMcastClassAOctets,
       "rprClientStatsInMcastClassBCirFrames": rprClientStatsInMcastClassBCirFrames,
       "rprClientStatsInMcastClassBCirOctets": rprClientStatsInMcastClassBCirOctets,
       "rprClientStatsInMcastClassBEirFrames": rprClientStatsInMcastClassBEirFrames,
       "rprClientStatsInMcastClassBEirOctets": rprClientStatsInMcastClassBEirOctets,
       "rprClientStatsInMcastClassCFrames": rprClientStatsInMcastClassCFrames,
       "rprClientStatsInMcastClassCOctets": rprClientStatsInMcastClassCOctets,
       "rprClientStatsInBcastFrames": rprClientStatsInBcastFrames,
       "rprClientStatsOutUcastClassAFrames": rprClientStatsOutUcastClassAFrames,
       "rprClientStatsOutUcastClassAOctets": rprClientStatsOutUcastClassAOctets,
       "rprClientStatsOutUcastClassBCirFrames": rprClientStatsOutUcastClassBCirFrames,
       "rprClientStatsOutUcastClassBCirOctets": rprClientStatsOutUcastClassBCirOctets,
       "rprClientStatsOutUcastClassBEirFrames": rprClientStatsOutUcastClassBEirFrames,
       "rprClientStatsOutUcastClassBEirOctets": rprClientStatsOutUcastClassBEirOctets,
       "rprClientStatsOutUcastClassCFrames": rprClientStatsOutUcastClassCFrames,
       "rprClientStatsOutUcastClassCOctets": rprClientStatsOutUcastClassCOctets,
       "rprClientStatsOutMcastClassAFrames": rprClientStatsOutMcastClassAFrames,
       "rprClientStatsOutMcastClassAOctets": rprClientStatsOutMcastClassAOctets,
       "rprClientStatsOutMcastClassBCirFrames": rprClientStatsOutMcastClassBCirFrames,
       "rprClientStatsOutMcastClassBCirOctets": rprClientStatsOutMcastClassBCirOctets,
       "rprClientStatsOutMcastClassBEirFrames": rprClientStatsOutMcastClassBEirFrames,
       "rprClientStatsOutMcastClassBEirOctets": rprClientStatsOutMcastClassBEirOctets,
       "rprClientStatsOutMcastClassCFrames": rprClientStatsOutMcastClassCFrames,
       "rprClientStatsOutMcastClassCOctets": rprClientStatsOutMcastClassCOctets,
       "rprClientStatsOutBcastFrames": rprClientStatsOutBcastFrames,
       "rprSpanErrorCounters": rprSpanErrorCounters,
       "rprSpanErrorCountersCurrentTable": rprSpanErrorCountersCurrentTable,
       "rprSpanErrorCountersCurrentEntry": rprSpanErrorCountersCurrentEntry,
       "rprSpanErrorCurrentIfIndex": rprSpanErrorCurrentIfIndex,
       "rprSpanErrorCurrentSpan": rprSpanErrorCurrentSpan,
       "rprSpanErrorCurrentTtlExpFrames": rprSpanErrorCurrentTtlExpFrames,
       "rprSpanErrorCurrentTooLongFrames": rprSpanErrorCurrentTooLongFrames,
       "rprSpanErrorCurrentTooShortFrames": rprSpanErrorCurrentTooShortFrames,
       "rprSpanErrorCurrentBadHecFrames": rprSpanErrorCurrentBadHecFrames,
       "rprSpanErrorCurrentBadFcsFrames": rprSpanErrorCurrentBadFcsFrames,
       "rprSpanErrorCurrentSelfSrcUcastFrames": rprSpanErrorCurrentSelfSrcUcastFrames,
       "rprSpanErrorCurrentPmdAbortFrames": rprSpanErrorCurrentPmdAbortFrames,
       "rprSpanErrorCurrentBadAddrFrames": rprSpanErrorCurrentBadAddrFrames,
       "rprSpanErrorCurrentBadParityFrames": rprSpanErrorCurrentBadParityFrames,
       "rprSpanErrorCurrentContainedFrames": rprSpanErrorCurrentContainedFrames,
       "rprSpanErrorCurrentScffErrors": rprSpanErrorCurrentScffErrors,
       "rprSpanErrorCurrentErroredSeconds": rprSpanErrorCurrentErroredSeconds,
       "rprSpanErrorCurrentSeverelyErroredSeconds": rprSpanErrorCurrentSeverelyErroredSeconds,
       "rprSpanErrorCurrentUnavailableSeconds": rprSpanErrorCurrentUnavailableSeconds,
       "rprSpanErrorCountersIntervalTable": rprSpanErrorCountersIntervalTable,
       "rprSpanErrorCountersIntervalEntry": rprSpanErrorCountersIntervalEntry,
       "rprSpanErrorIntervalIfIndex": rprSpanErrorIntervalIfIndex,
       "rprSpanErrorIntervalSpan": rprSpanErrorIntervalSpan,
       "rprSpanErrorIntervalNumber": rprSpanErrorIntervalNumber,
       "rprSpanErrorIntervalValidData": rprSpanErrorIntervalValidData,
       "rprSpanErrorIntervalTimeElapsed": rprSpanErrorIntervalTimeElapsed,
       "rprSpanErrorIntervalTtlExpFrames": rprSpanErrorIntervalTtlExpFrames,
       "rprSpanErrorIntervalTooLongFrames": rprSpanErrorIntervalTooLongFrames,
       "rprSpanErrorIntervalTooShortFrames": rprSpanErrorIntervalTooShortFrames,
       "rprSpanErrorIntervalBadHecFrames": rprSpanErrorIntervalBadHecFrames,
       "rprSpanErrorIntervalBadFcsFrames": rprSpanErrorIntervalBadFcsFrames,
       "rprSpanErrorIntervalSelfSrcUcastFrames": rprSpanErrorIntervalSelfSrcUcastFrames,
       "rprSpanErrorIntervalPmdAbortFrames": rprSpanErrorIntervalPmdAbortFrames,
       "rprSpanErrorIntervalBadAddrFrames": rprSpanErrorIntervalBadAddrFrames,
       "rprSpanErrorIntervalBadParityFrames": rprSpanErrorIntervalBadParityFrames,
       "rprSpanErrorIntervalContainedFrames": rprSpanErrorIntervalContainedFrames,
       "rprSpanErrorIntervalScffErrors": rprSpanErrorIntervalScffErrors,
       "rprSpanErrorIntervalErroredSeconds": rprSpanErrorIntervalErroredSeconds,
       "rprSpanErrorIntervalSeverelyErroredSeconds": rprSpanErrorIntervalSeverelyErroredSeconds,
       "rprSpanErrorIntervalUnavailableSeconds": rprSpanErrorIntervalUnavailableSeconds,
       "rprSpanErrorCountersDayTable": rprSpanErrorCountersDayTable,
       "rprSpanErrorCountersDayEntry": rprSpanErrorCountersDayEntry,
       "rprSpanErrorDayIfIndex": rprSpanErrorDayIfIndex,
       "rprSpanErrorDaySpan": rprSpanErrorDaySpan,
       "rprSpanErrorDayTtlExpFrames": rprSpanErrorDayTtlExpFrames,
       "rprSpanErrorDayTooLongFrames": rprSpanErrorDayTooLongFrames,
       "rprSpanErrorDayTooShortFrames": rprSpanErrorDayTooShortFrames,
       "rprSpanErrorDayBadHecFrames": rprSpanErrorDayBadHecFrames,
       "rprSpanErrorDayBadFcsFrames": rprSpanErrorDayBadFcsFrames,
       "rprSpanErrorDaySelfSrcUcastFrames": rprSpanErrorDaySelfSrcUcastFrames,
       "rprSpanErrorDayPmdAbortFrames": rprSpanErrorDayPmdAbortFrames,
       "rprSpanErrorDayBadAddrFrames": rprSpanErrorDayBadAddrFrames,
       "rprSpanErrorDayBadParityFrames": rprSpanErrorDayBadParityFrames,
       "rprSpanErrorDayContainedFrames": rprSpanErrorDayContainedFrames,
       "rprSpanErrorDayScffErrors": rprSpanErrorDayScffErrors,
       "rprSpanErrorDayErroredSeconds": rprSpanErrorDayErroredSeconds,
       "rprSpanErrorDaySeverelyErroredSeconds": rprSpanErrorDaySeverelyErroredSeconds,
       "rprSpanErrorDayUnavailableSeconds": rprSpanErrorDayUnavailableSeconds,
       "rprSpanErrorCountersStatsTable": rprSpanErrorCountersStatsTable,
       "rprSpanErrorCountersStatsEntry": rprSpanErrorCountersStatsEntry,
       "rprSpanErrorStatsIfIndex": rprSpanErrorStatsIfIndex,
       "rprSpanErrorStatsSpan": rprSpanErrorStatsSpan,
       "rprSpanErrorStatsTtlExpFrames": rprSpanErrorStatsTtlExpFrames,
       "rprSpanErrorStatsTooLongFrames": rprSpanErrorStatsTooLongFrames,
       "rprSpanErrorStatsTooShortFrames": rprSpanErrorStatsTooShortFrames,
       "rprSpanErrorStatsBadHecFrames": rprSpanErrorStatsBadHecFrames,
       "rprSpanErrorStatsBadFcsFrames": rprSpanErrorStatsBadFcsFrames,
       "rprSpanErrorStatsSelfSrcUcastFrames": rprSpanErrorStatsSelfSrcUcastFrames,
       "rprSpanErrorStatsPmdAbortFrames": rprSpanErrorStatsPmdAbortFrames,
       "rprSpanErrorStatsBadAddrFrames": rprSpanErrorStatsBadAddrFrames,
       "rprSpanErrorStatsBadParityFrames": rprSpanErrorStatsBadParityFrames,
       "rprSpanErrorStatsContainedFrames": rprSpanErrorStatsContainedFrames,
       "rprSpanErrorStatsScffErrors": rprSpanErrorStatsScffErrors,
       "rprConformance": rprConformance,
       "rprGroups": rprGroups,
       "rprIfGroup": rprIfGroup,
       "rprIfGroupOpt": rprIfGroupOpt,
       "rprIfStatsControlGroup": rprIfStatsControlGroup,
       "rprSpanGroup": rprSpanGroup,
       "rprSpanGroupOpt": rprSpanGroupOpt,
       "rprSpanProtectionGroup": rprSpanProtectionGroup,
       "rprTopoGroup": rprTopoGroup,
       "rprFairnessGroup": rprFairnessGroup,
       "rprFairnessGroupOpt": rprFairnessGroupOpt,
       "rprOamGroup": rprOamGroup,
       "rprIfChangeSummaryGroup": rprIfChangeSummaryGroup,
       "rprSpanCurrentGroup": rprSpanCurrentGroup,
       "rprSpanIntervalGroup": rprSpanIntervalGroup,
       "rprSpanDayGroup": rprSpanDayGroup,
       "rprSpanStatsGroup": rprSpanStatsGroup,
       "rprClientCurrentGroup": rprClientCurrentGroup,
       "rprClientIntervalGroup": rprClientIntervalGroup,
       "rprClientDayGroup": rprClientDayGroup,
       "rprClientStatsGroup": rprClientStatsGroup,
       "rprErrorCurrentGroup": rprErrorCurrentGroup,
       "rprErrorIntervalGroup": rprErrorIntervalGroup,
       "rprErrorDayGroup": rprErrorDayGroup,
       "rprErrorStatsGroup": rprErrorStatsGroup,
       "rprCompliances": rprCompliances,
       "rprModuleTotalStatsCompliance": rprModuleTotalStatsCompliance}
)
