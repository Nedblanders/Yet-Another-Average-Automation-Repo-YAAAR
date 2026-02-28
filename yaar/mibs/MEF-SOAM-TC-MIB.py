# SNMP MIB module (MEF-SOAM-TC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MEF-SOAM-TC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:34:44 2026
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

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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
 enterprises,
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
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

mefSoamTcMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 15007, 1, 1)
)
if mibBuilder.loadTexts:
    mefSoamTcMib.setRevisions(
        ("2012-01-10 00:00",
         "2010-10-11 00:00")
    )
if mibBuilder.loadTexts:
    mefSoamTcMib.setLastUpdated("201201100000Z")
if mibBuilder.loadTexts:
    mefSoamTcMib.setOrganization("Metro Ethernet Forum")
if mibBuilder.loadTexts:
    mefSoamTcMib.setContactInfo("Web URL: http://metroethernetforum.org/ E-mail: mibs@metroethernetforum.org Postal: Metro Ethernet Forum 6033 W. Century Boulevard, Suite 830 Los Angeles, CA 90045 U.S.A. Phone: +1 310-642-2800 Fax: +1 310-642-2808")
if mibBuilder.loadTexts:
    mefSoamTcMib.setDescription("This MIB module defines the textual conventions used throughout the Ethernet Services Operations, Administration and Maintenance MIB modules. Copyright 2010 Metro Ethernet Forum. All rights reserved.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MefSoamTcAvailabilityType(TextualConvention, Integer32):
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
        *(("available", 1),
          ("unavailable", 2),
          ("unknown", 3))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type defines the availability of a session, measured by a loss measurement session. The valid enumerated values associated with this type are: available(1) indicates the MEP is available. unavailable(2) indicates the MEP is unavailable. unknown(3) indicates the availability is not known, for instance because insufficient time has passed to make an availability calculation, the time has been excluded because of a maintenance interval, or because availability measurement is not enabled. "


class MefSoamTcConnectivityStatusType(TextualConvention, Integer32):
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
        *(("inactive", 1),
          ("active", 2),
          ("partiallyActive", 3))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type defines the connectivity status of a Maintenance Entity (ME) or a Maintenance Entity Group (MEG). The valid enumerated values associated with this type are: inactive(1) indicates an inactive connectivity state of a group and refers to the inability to exchange SOAM PDU frame among any of the entities in a group. active(2) indicates an active connectivity state of a group and refers to the ability to exchange SOAM PDU frames among all the entities in a group partiallyActive(3) indicates a partially active connectivity state of a group and refers to the ability to exchange SOAM PDU frames among some entities of a group. This enumerated value is only applicable for Multipoint-to-Multipoint MEG. "
    if mibBuilder.loadTexts:
        reference = "[MEF17] 9.2 and [MEF7.1] III.2 Enumeration"


class MefSoamTcDataPatternType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("zeroPattern", 1),
          ("onesPattern", 2))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type indicates the type of data pattern to be sent in an OAM PDU Data TLV. The valid enumerated values associated with this type are: zeroPattern(1) indicates the Data TLV contains all zeros onesPattern(2) indicates the Data TLV contains all ones "


class MefSoamTcDelayMeasurementBinType(TextualConvention, Integer32):
    status = "current"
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("twoWayFrameDelay", 1),
          ("forwardFrameDelay", 2),
          ("backwardFrameDelay", 3),
          ("twoWayIfdv", 4),
          ("forwardIfdv", 5),
          ("backwardIfdv", 6),
          ("twoWayFrameDelayRange", 7),
          ("forwardFrameDelayRange", 8),
          ("backwardFrameDelayRange", 9))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type is used to distinguish between measurement bins for Frame Delay, Frame Delay Range, and Inter-frame Delay variation. The valid enumerated values associated with this type are: twoWayFrameDelay(1) indicates a measurement bin for two-way Frame Delay. forwardFrameDelay(2) indicates a measurement bin for one-way Frame Delay in the forward direction. backwardFrameDelay(3) indicates a measurement bin for one-way Frame Delay in the backward direction. twoWayIfdv(4) indicates a measurement bin for two-way Inter-frame Delay Variation. forwardIfdv(5) indicates a measurement bin for one-way Inter-frame Delay Variation in the forward direction. backwardIfdv(6) indicates a measurement bin for one-way Inter-frame Delay Variation in the backward direction. twoWayFrameDelayRange(7) indicates a measurement bin for two-way Frame Delay Range. forwardFrameDelayRange(8) indicates a measurement bin for one-way Frame Delay Range in the forward direction. backwardFrameDelayRange(9) indicates a measurement bin for one-way Frame Delay Range in the backward direction. "


class MefSoamTcIntervalTypeAisLck(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("oneSecond", 1),
          ("oneMinute", 2))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type defines the AIS/LCK transmission time interval for an Alarm Indication Signal (AIS) or LCK frame. The valid enumerated values associated with this type are: oneSecond(1) indicates a one second transmission interval. oneMinute(2) indicates a one minute transmission interval. "
    if mibBuilder.loadTexts:
        reference = "[MEF7.1] III.2 Enumeration, [Y.1731] 7.4, 7.6"


class MefSoamTcMeasurementPeriodType(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 3600000),
    )

    if mibBuilder.loadTexts:
        description = "Indicates the transmission time between the SOAM PM frames for a PM session, in ms. "
    if mibBuilder.loadTexts:
        reference = "[MEF SOAM-PM] R56"


class MefSoamTcMegIdType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              32)
        )
    )
    namedValues = NamedValues(
        *(("primaryVid", 1),
          ("charString", 2),
          ("unsignedInt16", 3),
          ("rfc2865VpnId", 4),
          ("iccBased", 32))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type indicates the format of the MEG ID that is sent in the OAM PDUs. Types 1-4 are more fully explained in [CFM] 17.5. Type 32 is from [Y.1731] Annex A. The valid enumerated values associated with this type are: primaryVid(1) Primary VLAN ID. 12 bits represented in a 2-octet integer: - 4 least significant bits of the first byte contains the 4 most significant bits of the 12 bits primary VID - second byte contains the 8 least significant bits of the primary VID 0 1 2 3 4 5 6 7 8 +-+-+-+-+-+-+-+-+ |0 0 0 0| (MSB) | +-+-+-+-+-+-+-+-+ | VID LSB | +-+-+-+-+-+-+-+-+ charString(2) RFC2579 DisplayString, except that the character codes 0-31 (decimal) are not used. (1..45) octets unsignedInt16 (3) 2-octet integer/big endian rfc2865VpnId(4) RFC 2685 VPN ID 3 octet VPN authority Organizationally Unique Identifier followed by 4 octet VPN index identifying VPN according to the OUI: 0 1 2 3 4 5 6 7 8 +-+-+-+-+-+-+-+-+ | VPN OUI (MSB) | +-+-+-+-+-+-+-+-+ | VPN OUI | +-+-+-+-+-+-+-+-+ | VPN OUI (LSB) | +-+-+-+-+-+-+-+-+ |VPN Index (MSB)| +-+-+-+-+-+-+-+-+ | VPN Index | +-+-+-+-+-+-+-+-+ | VPN Index | +-+-+-+-+-+-+-+-+ |VPN Index (LSB)| +-+-+-+-+-+-+-+-+ iccBased (32) ICC-based MEG ID Format, thirteen octet field "
    if mibBuilder.loadTexts:
        reference = "[Y.1731] Table A-1, [CFM] 17.5, 21.6.5.1"


class MefSoamTcOperationTimeType(TextualConvention, Integer32):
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
        *(("none", 1),
          ("immediate", 2),
          ("relative", 3),
          ("fixed", 4))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type indicates the operation type start or end time to indicate when an OAM operation is initiated or stopped. The valid enumerated values associated with this type are: none(1) The operation is never started or is stopped immediately if used to indicate a start time, or the operation never ends if it is used to indicate an end time immediate(2) The operation is to begin immediately relative(3) The operation is to begin at a relative time from the current time or stop a relative time after it has started fixed(4) The operation is to begin/stop at the given UTC time/date "
    if mibBuilder.loadTexts:
        reference = "[SOAM-PM] R2, [SOAM-FM] 8.7"


class MefSoamTcSessionType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("proactive", 1),
          ("onDemand", 2))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type defines the status of PM session of a MEP. The valid enumerated values associated with this type are: proactive(1) indicates the measurement instance is Proactive onDemand(2) indicates the measurement instance is On-demand "


class MefSoamTcStatusType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("notActive", 2))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type defines the status of PM session of a MEP. The valid enumerated values associated with this type are: active(1) indicates the measurement instance is active notActive(2) indicates the measurement instance is not active "


class MefSoamTcTestPatternType(TextualConvention, Integer32):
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
        *(("null", 1),
          ("nullCrc32", 2),
          ("prbs", 3),
          ("prbsCrc32", 4))
    )

    if mibBuilder.loadTexts:
        description = "This enumeration data type indicates the type of test pattern to be sent in an OAM PDU Test TLV. The valid enumerated values associated with this type are: null(1) Null signal without CRC-32 nullCrc32(2) Null signal with CRC-32 prbs(3) PRBS 2^31-1 without CRC-32 prbsCrc32(4) PRBS 2^31-1 with CRC-32 "
    if mibBuilder.loadTexts:
        reference = "[MEF7.1], Appendix III.2 Enumeration, [Y.1731] 7.7"


# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MEF-SOAM-TC-MIB",
    **{"MefSoamTcAvailabilityType": MefSoamTcAvailabilityType,
       "MefSoamTcConnectivityStatusType": MefSoamTcConnectivityStatusType,
       "MefSoamTcDataPatternType": MefSoamTcDataPatternType,
       "MefSoamTcDelayMeasurementBinType": MefSoamTcDelayMeasurementBinType,
       "MefSoamTcIntervalTypeAisLck": MefSoamTcIntervalTypeAisLck,
       "MefSoamTcMeasurementPeriodType": MefSoamTcMeasurementPeriodType,
       "MefSoamTcMegIdType": MefSoamTcMegIdType,
       "MefSoamTcOperationTimeType": MefSoamTcOperationTimeType,
       "MefSoamTcSessionType": MefSoamTcSessionType,
       "MefSoamTcStatusType": MefSoamTcStatusType,
       "MefSoamTcTestPatternType": MefSoamTcTestPatternType,
       "mefSoamTcMib": mefSoamTcMib}
)
