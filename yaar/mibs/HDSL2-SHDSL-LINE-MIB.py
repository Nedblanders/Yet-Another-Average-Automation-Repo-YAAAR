# SNMP MIB module (HDSL2-SHDSL-LINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\HDSL2-SHDSL-LINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:30:27 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(PerfCurrentCount,
 PerfIntervalCount) = mibBuilder.importSymbols(
    "PerfHist-TC-MIB",
    "PerfCurrentCount",
    "PerfIntervalCount")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

hdsl2ShdslMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 48)
)
if mibBuilder.loadTexts:
    hdsl2ShdslMIB.setRevisions(
        ("2011-12-21 00:00",
         "2005-12-07 00:00",
         "2002-05-09 00:00")
    )
if mibBuilder.loadTexts:
    hdsl2ShdslMIB.setLastUpdated("201112210000Z")
if mibBuilder.loadTexts:
    hdsl2ShdslMIB.setOrganization("ADSLMIB Working Group")
if mibBuilder.loadTexts:
    hdsl2ShdslMIB.setContactInfo("WG-email: adslmib@ietf.org WG-URL: http://www.ietf.org/html.charters/adslmib-charter.html Info: https://www1.ietf.org/mailman/listinfo/adslmib Chair: Mike Sneed Sand Channel Systems Postal: 1210-203 Westview Ln Raleigh NC 27605 USA Email: sneedmike@hotmail.com Phone: +1 206 600 7022 Co-Chair Bob Ray PESA Switching Systems, Inc. Postal 330-A Wynn Drive Huntsville, AL 35805 USA Phone +1 256 726 9200 ext. 142 Co-editor: Clay Sikes Zhone Technologies, Inc. Postal: 8545 126th Ave. N. Largo, FL 33772 USA Email: csikes@zhone.com Phone: +1 727 530 8257 Co-editor: Bob Ray PESA Switching Systems, Inc. Postal: 330-A Wynn Drive Huntsville, AL 35805 USA Email: rray@pesa.com Phone: +1 256 726 9200 ext. 142 Co-editor: Rajesh Abbi Alcatel USA Postal: 2301 Sugar Bush Road Raleigh, NC 27612-3339 USA Email: Rajesh.Abbi@alcatel.com Phone: +1 919 850 6194")
if mibBuilder.loadTexts:
    hdsl2ShdslMIB.setDescription("This MIB module defines a collection of objects for managing HDSL2/SHDSL lines. An agent may reside at either end of the line; however, the MIB module is designed to require no management communication between the modems beyond that inherent in the low-level EOC line protocol as defined in ANSI T1E1.4/2000-006 (for HDSL2 lines) or in ITU G.991.2 (for SHDSL lines). Copyright (C) The Internet Society (2005). This version of this MIB module is part of RFC 4319; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Hdsl2ShdslPerfCurrDayCount(TextualConvention, Gauge32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "A gauge associated with interface performance measurements in a current 1-day (24 hour) measurement interval. The value of this gauge starts at zero at the beginning of an interval and is increased when associated events occur, until the end of the 1-day interval. At that time, the value of the gauge is stored in the previous 1-day history interval, as defined in a companion object of type Hdsl2Shdsl1DayIntevalCount, and the current interval gauge is restarted at zero. In the case where the agent has no valid data available for this interval, the corresponding object instance is not available, and upon a retrieval request, a corresponding error message shall be returned to indicate that this instance does not exist. Please note that zero is a valid value."


class Hdsl2Shdsl1DayIntervalCount(TextualConvention, Gauge32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "A counter associated with interface performance measurements during the most previous 1-day (24 hour) measurement interval. The value of this gauge is equal to the value of the current day gauge, as defined in a companion object of type Hdsl2ShdslPerfCurrDayCount, at the end of its most recent interval. In the case where the agent has no valid data available for this interval, the corresponding object instance is not available, and upon a retrieval request, a corresponding error message shall be returned to indicate that this instance does not exist."


class Hdsl2ShdslPerfTimeElapsed(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )

    if mibBuilder.loadTexts:
        description = "The number of seconds that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock or the addition of a leap second, the current interval exceeds the maximum value, the agent will return the maximum value. For 15-minute intervals, the range is limited to (0..899). For 24-hour intervals, the range is limited to (0..86399)."


class Hdsl2ShdslPerfIntervalThreshold(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )

    if mibBuilder.loadTexts:
        description = "This convention defines a range of values that may be set in a fault threshold alarm control. As the number of seconds in a 15-minute interval numbers at most 900, objects of this type may have a range of 0...900, where the value of 0 disables the alarm."


class Hdsl2ShdslUnitId(TextualConvention, Integer32):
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
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("xtuC", 1),
          ("xtuR", 2),
          ("xru1", 3),
          ("xru2", 4),
          ("xru3", 5),
          ("xru4", 6),
          ("xru5", 7),
          ("xru6", 8),
          ("xru7", 9),
          ("xru8", 10))
    )

    if mibBuilder.loadTexts:
        description = "This is the unique identification for all units in an HDSL2/SHDSL span. It is based on the EOC unit addressing scheme with reference to the xtuC."


class Hdsl2ShdslUnitSide(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("networkSide", 1),
          ("customerSide", 2))
    )

    if mibBuilder.loadTexts:
        description = "This is the referenced side of an HDSL2/SHDSL unit - Network or Customer side. The side facing the Network is the Network side, while the side facing the Customer is the Customer side."


class Hdsl2ShdslWirePair(TextualConvention, Integer32):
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
        *(("wirePair1", 1),
          ("wirePair2", 2),
          ("wirePair3", 3),
          ("wirePair4", 4))
    )

    if mibBuilder.loadTexts:
        description = "This is the referenced pair of wires in an HDSL2/SHDSL segment. HDSL2 only supports a single pair (wirePair1 or two wire), SHDSL lines support an optional second pair (wirePair2 or four wire), and G.shdsl.bis support an optional third pair (wirePair3 or six wire) and an optional fourth pair (wirePair4 or eight wire)."


class Hdsl2ShdslTransmissionModeType(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("region1", 0),
          ("region2", 1))
    )
    if mibBuilder.loadTexts:
        description = "Contains the regional setting of the HDSL2/SHDSL span, represented as a bit-map of possible settings. The various bit positions are as follows: Bit Meaning Description 1 region 1 Indicates ITU-T G.991.2 Annex A. 2 region 2 Indicates ITU-T G.991.2 Annex B."


class Hdsl2ShdslClockReferenceType(TextualConvention, Integer32):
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
        *(("localClk", 1),
          ("networkClk", 2),
          ("dataOrNetworkClk", 3),
          ("dataClk", 4))
    )

    if mibBuilder.loadTexts:
        description = "The various STU-C symbol clock references for the HDSL2/SHDSL span, represented as an enumeration."


# MIB Managed Objects in the order of their OIDs

_Hdsl2ShdslNotifications_ObjectIdentity = ObjectIdentity
hdsl2ShdslNotifications = _Hdsl2ShdslNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 48, 0)
)
_Hdsl2ShdslMibObjects_ObjectIdentity = ObjectIdentity
hdsl2ShdslMibObjects = _Hdsl2ShdslMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 48, 1)
)
_Hdsl2ShdslSpanConfTable_Object = MibTable
hdsl2ShdslSpanConfTable = _Hdsl2ShdslSpanConfTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 1)
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfTable.setDescription("This table supports overall configuration of HDSL2/SHDSL spans. Entries in this table MUST be maintained in a persistent manner.")
_Hdsl2ShdslSpanConfEntry_Object = MibTableRow
hdsl2ShdslSpanConfEntry = _Hdsl2ShdslSpanConfEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 1, 1)
)
hdsl2ShdslSpanConfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfEntry.setDescription("An entry in the hdsl2ShdslSpanConfTable. Each entry represents the complete span in a single HDSL2/SHDSL line. It is indexed by the ifIndex of the associated HDSL2/SHDSL line.")


class _Hdsl2ShdslSpanConfNumRepeaters_Type(Unsigned32):
    """Custom type hdsl2ShdslSpanConfNumRepeaters based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8),
    )


_Hdsl2ShdslSpanConfNumRepeaters_Type.__name__ = "Unsigned32"
_Hdsl2ShdslSpanConfNumRepeaters_Object = MibTableColumn
hdsl2ShdslSpanConfNumRepeaters = _Hdsl2ShdslSpanConfNumRepeaters_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 1, 1, 1),
    _Hdsl2ShdslSpanConfNumRepeaters_Type()
)
hdsl2ShdslSpanConfNumRepeaters.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfNumRepeaters.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfNumRepeaters.setUnits("repeaters")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfNumRepeaters.setDescription("This object provisions the number of repeaters/regenerators in this HDSL2/SHDSL span.")


class _Hdsl2ShdslSpanConfProfile_Type(SnmpAdminString):
    """Custom type hdsl2ShdslSpanConfProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_Hdsl2ShdslSpanConfProfile_Type.__name__ = "SnmpAdminString"
_Hdsl2ShdslSpanConfProfile_Object = MibTableColumn
hdsl2ShdslSpanConfProfile = _Hdsl2ShdslSpanConfProfile_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 1, 1, 2),
    _Hdsl2ShdslSpanConfProfile_Type()
)
hdsl2ShdslSpanConfProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfile.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfile.setDescription("This object is a pointer to a span configuration profile in the hdsl2ShdslSpanConfProfileTable, which applies to this span. The value of this object is the index of the referenced profile in the hdsl2ShdslSpanConfProfileTable. Note that span configuration profiles are only applicable to SHDSL lines. HDSL2 lines MUST reference the default profile, 'DEFVAL'. By default, this object will have the value 'DEFVAL' (the index of the default profile). Any attempt to set this object to a value that is not the value of the index for an active entry in the profile table, hdsl2ShdslSpanConfProfileTable, MUST be rejected.")


class _Hdsl2ShdslSpanConfAlarmProfile_Type(SnmpAdminString):
    """Custom type hdsl2ShdslSpanConfAlarmProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_Hdsl2ShdslSpanConfAlarmProfile_Type.__name__ = "SnmpAdminString"
_Hdsl2ShdslSpanConfAlarmProfile_Object = MibTableColumn
hdsl2ShdslSpanConfAlarmProfile = _Hdsl2ShdslSpanConfAlarmProfile_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 1, 1, 3),
    _Hdsl2ShdslSpanConfAlarmProfile_Type()
)
hdsl2ShdslSpanConfAlarmProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfAlarmProfile.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfAlarmProfile.setDescription("This object is a pointer to an alarm configuration profile in the hdsl2ShdslEndpointAlarmConfProfileTable. The value of this object is the index of the referenced profile in the hdsl2ShdslEndpointAlarmConfProfileTable. The alarm threshold configuration in the referenced profile will be used by default for all segment endpoints in this span. Individual endpoints may override this profile by explicitly specifying some other profile in the hdsl2ShdslEndpointConfTable. By default, this object will have the value 'DEFVAL' (the index of the default profile). Any attempt to set this object to a value that is not the value of the index for an active entry in the profile table, hdsl2ShdslEndpointAlarmConfProfileTable, MUST be rejected.")
_Hdsl2ShdslSpanStatusTable_Object = MibTable
hdsl2ShdslSpanStatusTable = _Hdsl2ShdslSpanStatusTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 2)
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanStatusTable.setDescription("This table provides overall status information of HDSL2/SHDSL spans. This table contains live data from equipment. As such, it is NOT persistent.")
_Hdsl2ShdslSpanStatusEntry_Object = MibTableRow
hdsl2ShdslSpanStatusEntry = _Hdsl2ShdslSpanStatusEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 2, 1)
)
hdsl2ShdslSpanStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanStatusEntry.setDescription("An entry in the hdsl2ShdslSpanStatusTable. Each entry represents the complete span in a single HDSL2/SHDSL line. It is indexed by the ifIndex of the associated HDSL2/SHDSL line.")


class _Hdsl2ShdslStatusNumAvailRepeaters_Type(Unsigned32):
    """Custom type hdsl2ShdslStatusNumAvailRepeaters based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8),
    )


_Hdsl2ShdslStatusNumAvailRepeaters_Type.__name__ = "Unsigned32"
_Hdsl2ShdslStatusNumAvailRepeaters_Object = MibTableColumn
hdsl2ShdslStatusNumAvailRepeaters = _Hdsl2ShdslStatusNumAvailRepeaters_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 2, 1, 1),
    _Hdsl2ShdslStatusNumAvailRepeaters_Type()
)
hdsl2ShdslStatusNumAvailRepeaters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusNumAvailRepeaters.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusNumAvailRepeaters.setDescription("Contains the actual number of repeaters/regenerators discovered in this HDSL2/SHDSL span.")


class _Hdsl2ShdslStatusMaxAttainableLineRate_Type(Unsigned32):
    """Custom type hdsl2ShdslStatusMaxAttainableLineRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Hdsl2ShdslStatusMaxAttainableLineRate_Type.__name__ = "Unsigned32"
_Hdsl2ShdslStatusMaxAttainableLineRate_Object = MibTableColumn
hdsl2ShdslStatusMaxAttainableLineRate = _Hdsl2ShdslStatusMaxAttainableLineRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 2, 1, 2),
    _Hdsl2ShdslStatusMaxAttainableLineRate_Type()
)
hdsl2ShdslStatusMaxAttainableLineRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusMaxAttainableLineRate.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusMaxAttainableLineRate.setUnits("bps")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusMaxAttainableLineRate.setDescription("Contains the maximum attainable line rate in this HDSL2/SHDSL span. This object provides the maximum rate the line is capable of achieving. This is based upon measurements made during line probing. This rate includes payload (user data) and any applicable framing overhead.")


class _Hdsl2ShdslStatusActualLineRate_Type(Unsigned32):
    """Custom type hdsl2ShdslStatusActualLineRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Hdsl2ShdslStatusActualLineRate_Type.__name__ = "Unsigned32"
_Hdsl2ShdslStatusActualLineRate_Object = MibTableColumn
hdsl2ShdslStatusActualLineRate = _Hdsl2ShdslStatusActualLineRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 2, 1, 3),
    _Hdsl2ShdslStatusActualLineRate_Type()
)
hdsl2ShdslStatusActualLineRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusActualLineRate.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusActualLineRate.setUnits("bps")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusActualLineRate.setDescription("Contains the actual line rate in this HDSL2/SHDSL span. This SHOULD equal ifSpeed. This rate includes payload (user data) and any applicable framing overhead")
_Hdsl2ShdslStatusTransmissionModeCurrent_Type = Hdsl2ShdslTransmissionModeType
_Hdsl2ShdslStatusTransmissionModeCurrent_Object = MibTableColumn
hdsl2ShdslStatusTransmissionModeCurrent = _Hdsl2ShdslStatusTransmissionModeCurrent_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 2, 1, 4),
    _Hdsl2ShdslStatusTransmissionModeCurrent_Type()
)
hdsl2ShdslStatusTransmissionModeCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusTransmissionModeCurrent.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusTransmissionModeCurrent.setDescription("Contains the current Power Spectral Density (PSD) regional setting of the HDSL2/SHDSL span.")


class _Hdsl2ShdslStatusMaxAttainablePayloadRate_Type(Unsigned32):
    """Custom type hdsl2ShdslStatusMaxAttainablePayloadRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Hdsl2ShdslStatusMaxAttainablePayloadRate_Type.__name__ = "Unsigned32"
_Hdsl2ShdslStatusMaxAttainablePayloadRate_Object = MibTableColumn
hdsl2ShdslStatusMaxAttainablePayloadRate = _Hdsl2ShdslStatusMaxAttainablePayloadRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 2, 1, 5),
    _Hdsl2ShdslStatusMaxAttainablePayloadRate_Type()
)
hdsl2ShdslStatusMaxAttainablePayloadRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusMaxAttainablePayloadRate.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusMaxAttainablePayloadRate.setUnits("bps")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusMaxAttainablePayloadRate.setDescription("Contains the maximum attainable payload (user data) line rate in this HDSL2/SHDSL span. This object provides the maximum rate the line is capable of achieving. This is based upon measurements made during line probing. Any framing overhead is not included.")


class _Hdsl2ShdslStatusActualPayloadRate_Type(Unsigned32):
    """Custom type hdsl2ShdslStatusActualPayloadRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Hdsl2ShdslStatusActualPayloadRate_Type.__name__ = "Unsigned32"
_Hdsl2ShdslStatusActualPayloadRate_Object = MibTableColumn
hdsl2ShdslStatusActualPayloadRate = _Hdsl2ShdslStatusActualPayloadRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 2, 1, 6),
    _Hdsl2ShdslStatusActualPayloadRate_Type()
)
hdsl2ShdslStatusActualPayloadRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusActualPayloadRate.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusActualPayloadRate.setUnits("bps")
if mibBuilder.loadTexts:
    hdsl2ShdslStatusActualPayloadRate.setDescription("Contains the actual line rate in this HDSL2/SHDSL span. Any framing overhead is not included.")
_Hdsl2ShdslInventoryTable_Object = MibTable
hdsl2ShdslInventoryTable = _Hdsl2ShdslInventoryTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3)
)
if mibBuilder.loadTexts:
    hdsl2ShdslInventoryTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInventoryTable.setDescription("This table supports retrieval of unit inventory information available via the EOC from units in an HDSL2/SHDSL line. Entries in this table are dynamically created during the line discovery process. The life cycle for these entries is as follows: - xtu discovers a device, either a far-end xtu or an xru - an inventory table entry is created for the device - the line goes down for whatever reason - inventory table entries for unreachable devices are destroyed As these entries are created/destroyed dynamically, they are NOT persistent.")
_Hdsl2ShdslInventoryEntry_Object = MibTableRow
hdsl2ShdslInventoryEntry = _Hdsl2ShdslInventoryEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1)
)
hdsl2ShdslInventoryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvIndex"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslInventoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInventoryEntry.setDescription("An entry in the hdsl2ShdslInventoryTable. Each entry represents inventory information for a single unit in an HDSL2/SHDSL line. It is indexed by the ifIndex of the HDSL2/SHDSL line and the Hdsl2ShdslUnitId of the associated unit.")
_Hdsl2ShdslInvIndex_Type = Hdsl2ShdslUnitId
_Hdsl2ShdslInvIndex_Object = MibTableColumn
hdsl2ShdslInvIndex = _Hdsl2ShdslInvIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 1),
    _Hdsl2ShdslInvIndex_Type()
)
hdsl2ShdslInvIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    hdsl2ShdslInvIndex.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvIndex.setDescription("Each entry in this table corresponds to a physical element in an HDSL2/SHDSL span. It is based on the EOC unit addressing scheme with reference to the xtuC.")


class _Hdsl2ShdslInvVendorID_Type(OctetString):
    """Custom type hdsl2ShdslInvVendorID based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8


_Hdsl2ShdslInvVendorID_Type.__name__ = "OctetString"
_Hdsl2ShdslInvVendorID_Object = MibTableColumn
hdsl2ShdslInvVendorID = _Hdsl2ShdslInvVendorID_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 2),
    _Hdsl2ShdslInvVendorID_Type()
)
hdsl2ShdslInvVendorID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorID.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorID.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octets 25-32.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorID.setDescription("Vendor ID as reported in an Inventory Response message.")


class _Hdsl2ShdslInvVendorModelNumber_Type(OctetString):
    """Custom type hdsl2ShdslInvVendorModelNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(12, 12),
    )
    fixed_length = 12


_Hdsl2ShdslInvVendorModelNumber_Type.__name__ = "OctetString"
_Hdsl2ShdslInvVendorModelNumber_Object = MibTableColumn
hdsl2ShdslInvVendorModelNumber = _Hdsl2ShdslInvVendorModelNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 3),
    _Hdsl2ShdslInvVendorModelNumber_Type()
)
hdsl2ShdslInvVendorModelNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorModelNumber.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorModelNumber.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octets 33-44.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorModelNumber.setDescription("Vendor model number as reported in an Inventory Response message.")


class _Hdsl2ShdslInvVendorSerialNumber_Type(OctetString):
    """Custom type hdsl2ShdslInvVendorSerialNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(12, 12),
    )
    fixed_length = 12


_Hdsl2ShdslInvVendorSerialNumber_Type.__name__ = "OctetString"
_Hdsl2ShdslInvVendorSerialNumber_Object = MibTableColumn
hdsl2ShdslInvVendorSerialNumber = _Hdsl2ShdslInvVendorSerialNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 4),
    _Hdsl2ShdslInvVendorSerialNumber_Type()
)
hdsl2ShdslInvVendorSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorSerialNumber.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octets 45-56.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorSerialNumber.setDescription("Vendor serial number as reported in an Inventory Response message.")
_Hdsl2ShdslInvVendorEOCSoftwareVersion_Type = Integer32
_Hdsl2ShdslInvVendorEOCSoftwareVersion_Object = MibTableColumn
hdsl2ShdslInvVendorEOCSoftwareVersion = _Hdsl2ShdslInvVendorEOCSoftwareVersion_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 5),
    _Hdsl2ShdslInvVendorEOCSoftwareVersion_Type()
)
hdsl2ShdslInvVendorEOCSoftwareVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorEOCSoftwareVersion.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorEOCSoftwareVersion.setReference("G.991.2, Section 9.5.5.7.2, Discovery response - Message ID 129, Octet 12.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorEOCSoftwareVersion.setDescription("Vendor EOC version as reported in a Discovery Response message.")
_Hdsl2ShdslInvStandardVersion_Type = Integer32
_Hdsl2ShdslInvStandardVersion_Object = MibTableColumn
hdsl2ShdslInvStandardVersion = _Hdsl2ShdslInvStandardVersion_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 6),
    _Hdsl2ShdslInvStandardVersion_Type()
)
hdsl2ShdslInvStandardVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvStandardVersion.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvStandardVersion.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octet 2.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvStandardVersion.setDescription("Version of the HDSL2/SHDSL standard implemented, as reported in an Inventory Response message.")


class _Hdsl2ShdslInvVendorListNumber_Type(OctetString):
    """Custom type hdsl2ShdslInvVendorListNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 3),
    )
    fixed_length = 3


_Hdsl2ShdslInvVendorListNumber_Type.__name__ = "OctetString"
_Hdsl2ShdslInvVendorListNumber_Object = MibTableColumn
hdsl2ShdslInvVendorListNumber = _Hdsl2ShdslInvVendorListNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 7),
    _Hdsl2ShdslInvVendorListNumber_Type()
)
hdsl2ShdslInvVendorListNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorListNumber.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorListNumber.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octets 3-5.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorListNumber.setDescription("Vendor list number as reported in an Inventory Response message.")


class _Hdsl2ShdslInvVendorIssueNumber_Type(OctetString):
    """Custom type hdsl2ShdslInvVendorIssueNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_Hdsl2ShdslInvVendorIssueNumber_Type.__name__ = "OctetString"
_Hdsl2ShdslInvVendorIssueNumber_Object = MibTableColumn
hdsl2ShdslInvVendorIssueNumber = _Hdsl2ShdslInvVendorIssueNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 8),
    _Hdsl2ShdslInvVendorIssueNumber_Type()
)
hdsl2ShdslInvVendorIssueNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorIssueNumber.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorIssueNumber.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octets 6-7.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorIssueNumber.setDescription("Vendor issue number as reported in an Inventory Response message.")


class _Hdsl2ShdslInvVendorSoftwareVersion_Type(OctetString):
    """Custom type hdsl2ShdslInvVendorSoftwareVersion based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6


_Hdsl2ShdslInvVendorSoftwareVersion_Type.__name__ = "OctetString"
_Hdsl2ShdslInvVendorSoftwareVersion_Object = MibTableColumn
hdsl2ShdslInvVendorSoftwareVersion = _Hdsl2ShdslInvVendorSoftwareVersion_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 9),
    _Hdsl2ShdslInvVendorSoftwareVersion_Type()
)
hdsl2ShdslInvVendorSoftwareVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorSoftwareVersion.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorSoftwareVersion.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octets 8-13.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorSoftwareVersion.setDescription("Vendor software version as reported in an Inventory Response message.")


class _Hdsl2ShdslInvEquipmentCode_Type(OctetString):
    """Custom type hdsl2ShdslInvEquipmentCode based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(10, 10),
    )
    fixed_length = 10


_Hdsl2ShdslInvEquipmentCode_Type.__name__ = "OctetString"
_Hdsl2ShdslInvEquipmentCode_Object = MibTableColumn
hdsl2ShdslInvEquipmentCode = _Hdsl2ShdslInvEquipmentCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 10),
    _Hdsl2ShdslInvEquipmentCode_Type()
)
hdsl2ShdslInvEquipmentCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvEquipmentCode.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvEquipmentCode.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octets 14-23.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvEquipmentCode.setDescription("Equipment code conforming to ANSI T1.213, Coded Identification of Equipment Entities.")


class _Hdsl2ShdslInvVendorOther_Type(OctetString):
    """Custom type hdsl2ShdslInvVendorOther based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(12, 12),
    )
    fixed_length = 12


_Hdsl2ShdslInvVendorOther_Type.__name__ = "OctetString"
_Hdsl2ShdslInvVendorOther_Object = MibTableColumn
hdsl2ShdslInvVendorOther = _Hdsl2ShdslInvVendorOther_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 11),
    _Hdsl2ShdslInvVendorOther_Type()
)
hdsl2ShdslInvVendorOther.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorOther.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorOther.setReference("G.991.2, Section 9.5.5.7.4, Inventory response - Message ID 130, Octets 57-68.")
if mibBuilder.loadTexts:
    hdsl2ShdslInvVendorOther.setDescription("Other vendor information as reported in an Inventory Response message.")
_Hdsl2ShdslInvTransmissionModeCapability_Type = Hdsl2ShdslTransmissionModeType
_Hdsl2ShdslInvTransmissionModeCapability_Object = MibTableColumn
hdsl2ShdslInvTransmissionModeCapability = _Hdsl2ShdslInvTransmissionModeCapability_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 3, 1, 12),
    _Hdsl2ShdslInvTransmissionModeCapability_Type()
)
hdsl2ShdslInvTransmissionModeCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslInvTransmissionModeCapability.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInvTransmissionModeCapability.setDescription("Contains the transmission mode capability of the SHDSL unit.")
_Hdsl2ShdslEndpointConfTable_Object = MibTable
hdsl2ShdslEndpointConfTable = _Hdsl2ShdslEndpointConfTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 4)
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointConfTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointConfTable.setDescription("This table supports configuration parameters for segment endpoints in an HDSL2/SHDSL line. As this table is indexed by ifIndex, it MUST be maintained in a persistent manner.")
_Hdsl2ShdslEndpointConfEntry_Object = MibTableRow
hdsl2ShdslEndpointConfEntry = _Hdsl2ShdslEndpointConfEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 4, 1)
)
hdsl2ShdslEndpointConfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointSide"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointWirePair"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointConfEntry.setDescription("An entry in the hdsl2ShdslEndpointConfTable. Each entry represents a single segment endpoint in an HDSL2/SHDSL line. It is indexed by the ifIndex of the HDSL2/SHDSL line, the UnitId of the associated unit, the side of the unit, and the wire pair of the associated modem.")
_Hdsl2ShdslEndpointSide_Type = Hdsl2ShdslUnitSide
_Hdsl2ShdslEndpointSide_Object = MibTableColumn
hdsl2ShdslEndpointSide = _Hdsl2ShdslEndpointSide_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 4, 1, 1),
    _Hdsl2ShdslEndpointSide_Type()
)
hdsl2ShdslEndpointSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointSide.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointSide.setDescription("The side of the unit associated with this segment endpoint -- Network/Customer side -- as per the Hdsl2ShdslUnitSide textual convention.")
_Hdsl2ShdslEndpointWirePair_Type = Hdsl2ShdslWirePair
_Hdsl2ShdslEndpointWirePair_Object = MibTableColumn
hdsl2ShdslEndpointWirePair = _Hdsl2ShdslEndpointWirePair_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 4, 1, 2),
    _Hdsl2ShdslEndpointWirePair_Type()
)
hdsl2ShdslEndpointWirePair.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointWirePair.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointWirePair.setDescription("The wire pair of the modem associated with this segment endpoint as per the Hdsl2ShdslWirePair textual convention.")


class _Hdsl2ShdslEndpointAlarmConfProfile_Type(SnmpAdminString):
    """Custom type hdsl2ShdslEndpointAlarmConfProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_Hdsl2ShdslEndpointAlarmConfProfile_Type.__name__ = "SnmpAdminString"
_Hdsl2ShdslEndpointAlarmConfProfile_Object = MibTableColumn
hdsl2ShdslEndpointAlarmConfProfile = _Hdsl2ShdslEndpointAlarmConfProfile_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 4, 1, 3),
    _Hdsl2ShdslEndpointAlarmConfProfile_Type()
)
hdsl2ShdslEndpointAlarmConfProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfile.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfile.setDescription("This object configures the alarm threshold values to be used for this segment endpoint. The values are obtained from the alarm configuration profile referenced by this object. The value of this object is the index of the referenced profile in the hdsl2ShdslEndpointAlarmConfProfileTable, or NULL (a zero-length SnmpAdminString). If the value is a zero-length SnmpAdminString, the endpoint uses the default Alarm Configuration Profile for the associated span as per the hdsl2ShdslSpanConfAlarmProfile object in the hdsl2ShdslSpanConfTable. The default value of this object is a zero-length SnmpAdminString. Any attempt to set this object to a value that is not the value of the index for an active entry in the profile table, hdsl2ShdslEndpointAlarmConfProfileTable, MUST be rejected.")
_Hdsl2ShdslEndpointCurrTable_Object = MibTable
hdsl2ShdslEndpointCurrTable = _Hdsl2ShdslEndpointCurrTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5)
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrTable.setDescription("This table contains current status and performance information for segment endpoints in HDSL2/SHDSL lines. As with other tables in this MIB module indexed by ifIndex, entries in this table MUST be maintained in a persistent manner.")
_Hdsl2ShdslEndpointCurrEntry_Object = MibTableRow
hdsl2ShdslEndpointCurrEntry = _Hdsl2ShdslEndpointCurrEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1)
)
hdsl2ShdslEndpointCurrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointSide"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointWirePair"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrEntry.setDescription("An entry in the hdsl2ShdslEndpointCurrTable. Each entry contains status and performance information relating to a single segment endpoint. It is indexed by the ifIndex of the HDSL2/SHDSL line, the UnitId of the associated unit, the side of the unit, and the wire pair of the associated modem.")


class _Hdsl2ShdslEndpointCurrAtn_Type(Integer32):
    """Custom type hdsl2ShdslEndpointCurrAtn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-127, 128),
    )


_Hdsl2ShdslEndpointCurrAtn_Type.__name__ = "Integer32"
_Hdsl2ShdslEndpointCurrAtn_Object = MibTableColumn
hdsl2ShdslEndpointCurrAtn = _Hdsl2ShdslEndpointCurrAtn_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 1),
    _Hdsl2ShdslEndpointCurrAtn_Type()
)
hdsl2ShdslEndpointCurrAtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrAtn.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrAtn.setUnits("dB")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrAtn.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrAtn.setDescription("The current loop attenuation for this endpoint as reported in a Network or Customer Side Performance Status message.")


class _Hdsl2ShdslEndpointCurrSnrMgn_Type(Integer32):
    """Custom type hdsl2ShdslEndpointCurrSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-127, 128),
    )


_Hdsl2ShdslEndpointCurrSnrMgn_Type.__name__ = "Integer32"
_Hdsl2ShdslEndpointCurrSnrMgn_Object = MibTableColumn
hdsl2ShdslEndpointCurrSnrMgn = _Hdsl2ShdslEndpointCurrSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 2),
    _Hdsl2ShdslEndpointCurrSnrMgn_Type()
)
hdsl2ShdslEndpointCurrSnrMgn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrSnrMgn.setUnits("dB")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrSnrMgn.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrSnrMgn.setDescription("The current SNR margin for this endpoint as reported in a Status Response/SNR message.")


class _Hdsl2ShdslEndpointCurrStatus_Type(Bits):
    """Custom type hdsl2ShdslEndpointCurrStatus based on Bits"""
    namedValues = NamedValues(
        *(("noDefect", 0),
          ("powerBackoff", 1),
          ("deviceFault", 2),
          ("dcContinuityFault", 3),
          ("snrMarginAlarm", 4),
          ("loopAttenuationAlarm", 5),
          ("loswFailureAlarm", 6),
          ("configInitFailure", 7),
          ("protocolInitFailure", 8),
          ("noNeighborPresent", 9),
          ("loopbackActive", 10))
    )

_Hdsl2ShdslEndpointCurrStatus_Type.__name__ = "Bits"
_Hdsl2ShdslEndpointCurrStatus_Object = MibTableColumn
hdsl2ShdslEndpointCurrStatus = _Hdsl2ShdslEndpointCurrStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 3),
    _Hdsl2ShdslEndpointCurrStatus_Type()
)
hdsl2ShdslEndpointCurrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrStatus.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrStatus.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrStatus.setDescription("Contains the current state of the endpoint. This is a bit-map of possible conditions. The various bit positions are as follows: noDefect There are no defects on the line. powerBackoff Indicates enhanced Power Backoff. deviceFault Indicates that a vendor-dependent diagnostic or self-test fault has been detected. dcContinuityFault Indicates vendor-dependent conditions that interfere with span powering such as short and open circuits. snrMarginAlarm Indicates that the SNR margin has dropped below the alarm threshold. loopAttenuationAlarm Indicates that the loop attenuation exceeds the alarm threshold. loswFailureAlarm Indicates a forward LOSW alarm. configInitFailure Endpoint failure during initialization due to paired endpoint not able to support requested configuration. protocolInitFailure Endpoint failure during initialization due to incompatible protocol used by the paired endpoint. noNeighborPresent Endpoint failure during initialization due to no activation sequence detected from paired endpoint. loopbackActive A loopback is currently active at this segment endpoint. This is intended to supplement ifOperStatus. Note that there is a 1:1 relationship between the status bits defined in this object and the notification thresholds defined elsewhere in this MIB module.")
_Hdsl2ShdslEndpointES_Type = Counter32
_Hdsl2ShdslEndpointES_Object = MibTableColumn
hdsl2ShdslEndpointES = _Hdsl2ShdslEndpointES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 4),
    _Hdsl2ShdslEndpointES_Type()
)
hdsl2ShdslEndpointES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointES.setDescription("Count of Errored Seconds (ES) on this endpoint since the xU was last restarted.")
_Hdsl2ShdslEndpointSES_Type = Counter32
_Hdsl2ShdslEndpointSES_Object = MibTableColumn
hdsl2ShdslEndpointSES = _Hdsl2ShdslEndpointSES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 5),
    _Hdsl2ShdslEndpointSES_Type()
)
hdsl2ShdslEndpointSES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointSES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointSES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointSES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointSES.setDescription("Count of Severely Errored Seconds (SES) on this endpoint since the xU was last restarted.")
_Hdsl2ShdslEndpointCRCanomalies_Type = Counter32
_Hdsl2ShdslEndpointCRCanomalies_Object = MibTableColumn
hdsl2ShdslEndpointCRCanomalies = _Hdsl2ShdslEndpointCRCanomalies_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 6),
    _Hdsl2ShdslEndpointCRCanomalies_Type()
)
hdsl2ShdslEndpointCRCanomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCRCanomalies.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCRCanomalies.setUnits("detected CRC Anomalies")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCRCanomalies.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCRCanomalies.setDescription("Count of CRC anomalies on this endpoint since the xU was last restarted.")
_Hdsl2ShdslEndpointLOSWS_Type = Counter32
_Hdsl2ShdslEndpointLOSWS_Object = MibTableColumn
hdsl2ShdslEndpointLOSWS = _Hdsl2ShdslEndpointLOSWS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 7),
    _Hdsl2ShdslEndpointLOSWS_Type()
)
hdsl2ShdslEndpointLOSWS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointLOSWS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointLOSWS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointLOSWS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointLOSWS.setDescription("Count of Loss of Sync Word (LOSW) Seconds on this endpoint since the xU was last restarted.")
_Hdsl2ShdslEndpointUAS_Type = Counter32
_Hdsl2ShdslEndpointUAS_Object = MibTableColumn
hdsl2ShdslEndpointUAS = _Hdsl2ShdslEndpointUAS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 8),
    _Hdsl2ShdslEndpointUAS_Type()
)
hdsl2ShdslEndpointUAS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointUAS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointUAS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointUAS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointUAS.setDescription("Count of Unavailable Seconds (UAS) on this endpoint since the xU was last restarted.")
_Hdsl2ShdslEndpointCurr15MinTimeElapsed_Type = Hdsl2ShdslPerfTimeElapsed
_Hdsl2ShdslEndpointCurr15MinTimeElapsed_Object = MibTableColumn
hdsl2ShdslEndpointCurr15MinTimeElapsed = _Hdsl2ShdslEndpointCurr15MinTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 9),
    _Hdsl2ShdslEndpointCurr15MinTimeElapsed_Type()
)
hdsl2ShdslEndpointCurr15MinTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinTimeElapsed.setDescription("Total elapsed seconds in the current 15-minute interval.")
_Hdsl2ShdslEndpointCurr15MinES_Type = PerfCurrentCount
_Hdsl2ShdslEndpointCurr15MinES_Object = MibTableColumn
hdsl2ShdslEndpointCurr15MinES = _Hdsl2ShdslEndpointCurr15MinES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 10),
    _Hdsl2ShdslEndpointCurr15MinES_Type()
)
hdsl2ShdslEndpointCurr15MinES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinES.setDescription("Count of Errored Seconds (ES) in the current 15-minute interval.")
_Hdsl2ShdslEndpointCurr15MinSES_Type = PerfCurrentCount
_Hdsl2ShdslEndpointCurr15MinSES_Object = MibTableColumn
hdsl2ShdslEndpointCurr15MinSES = _Hdsl2ShdslEndpointCurr15MinSES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 11),
    _Hdsl2ShdslEndpointCurr15MinSES_Type()
)
hdsl2ShdslEndpointCurr15MinSES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinSES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinSES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinSES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinSES.setDescription("Count of Severely Errored Seconds (SES) in the current 15-minute interval.")
_Hdsl2ShdslEndpointCurr15MinCRCanomalies_Type = PerfCurrentCount
_Hdsl2ShdslEndpointCurr15MinCRCanomalies_Object = MibTableColumn
hdsl2ShdslEndpointCurr15MinCRCanomalies = _Hdsl2ShdslEndpointCurr15MinCRCanomalies_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 12),
    _Hdsl2ShdslEndpointCurr15MinCRCanomalies_Type()
)
hdsl2ShdslEndpointCurr15MinCRCanomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinCRCanomalies.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinCRCanomalies.setUnits("detected CRC Anomalies")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinCRCanomalies.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinCRCanomalies.setDescription("Count of CRC anomalies in the current 15-minute interval.")
_Hdsl2ShdslEndpointCurr15MinLOSWS_Type = PerfCurrentCount
_Hdsl2ShdslEndpointCurr15MinLOSWS_Object = MibTableColumn
hdsl2ShdslEndpointCurr15MinLOSWS = _Hdsl2ShdslEndpointCurr15MinLOSWS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 13),
    _Hdsl2ShdslEndpointCurr15MinLOSWS_Type()
)
hdsl2ShdslEndpointCurr15MinLOSWS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinLOSWS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinLOSWS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinLOSWS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinLOSWS.setDescription("Count of Loss of Sync Word (LOSW) Seconds in the current 15-minute interval.")
_Hdsl2ShdslEndpointCurr15MinUAS_Type = PerfCurrentCount
_Hdsl2ShdslEndpointCurr15MinUAS_Object = MibTableColumn
hdsl2ShdslEndpointCurr15MinUAS = _Hdsl2ShdslEndpointCurr15MinUAS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 14),
    _Hdsl2ShdslEndpointCurr15MinUAS_Type()
)
hdsl2ShdslEndpointCurr15MinUAS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinUAS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinUAS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinUAS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr15MinUAS.setDescription("Count of Unavailable Seconds (UAS) in the current 15-minute interval.")
_Hdsl2ShdslEndpointCurr1DayTimeElapsed_Type = Hdsl2ShdslPerfTimeElapsed
_Hdsl2ShdslEndpointCurr1DayTimeElapsed_Object = MibTableColumn
hdsl2ShdslEndpointCurr1DayTimeElapsed = _Hdsl2ShdslEndpointCurr1DayTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 15),
    _Hdsl2ShdslEndpointCurr1DayTimeElapsed_Type()
)
hdsl2ShdslEndpointCurr1DayTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayTimeElapsed.setDescription("Number of seconds that have elapsed since the beginning of the current 1-day interval.")
_Hdsl2ShdslEndpointCurr1DayES_Type = Hdsl2ShdslPerfCurrDayCount
_Hdsl2ShdslEndpointCurr1DayES_Object = MibTableColumn
hdsl2ShdslEndpointCurr1DayES = _Hdsl2ShdslEndpointCurr1DayES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 16),
    _Hdsl2ShdslEndpointCurr1DayES_Type()
)
hdsl2ShdslEndpointCurr1DayES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayES.setDescription("Count of Errored Seconds (ES) during the current day as measured by hdsl2ShdslEndpointCurr1DayTimeElapsed.")
_Hdsl2ShdslEndpointCurr1DaySES_Type = Hdsl2ShdslPerfCurrDayCount
_Hdsl2ShdslEndpointCurr1DaySES_Object = MibTableColumn
hdsl2ShdslEndpointCurr1DaySES = _Hdsl2ShdslEndpointCurr1DaySES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 17),
    _Hdsl2ShdslEndpointCurr1DaySES_Type()
)
hdsl2ShdslEndpointCurr1DaySES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DaySES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DaySES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DaySES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DaySES.setDescription("Count of Severely Errored Seconds (SES) during the current day as measured by hdsl2ShdslEndpointCurr1DayTimeElapsed.")
_Hdsl2ShdslEndpointCurr1DayCRCanomalies_Type = Hdsl2ShdslPerfCurrDayCount
_Hdsl2ShdslEndpointCurr1DayCRCanomalies_Object = MibTableColumn
hdsl2ShdslEndpointCurr1DayCRCanomalies = _Hdsl2ShdslEndpointCurr1DayCRCanomalies_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 18),
    _Hdsl2ShdslEndpointCurr1DayCRCanomalies_Type()
)
hdsl2ShdslEndpointCurr1DayCRCanomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayCRCanomalies.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayCRCanomalies.setUnits("detected CRC Anomalies")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayCRCanomalies.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayCRCanomalies.setDescription("Count of CRC anomalies during the current day as measured by hdsl2ShdslEndpointCurr1DayTimeElapsed.")
_Hdsl2ShdslEndpointCurr1DayLOSWS_Type = Hdsl2ShdslPerfCurrDayCount
_Hdsl2ShdslEndpointCurr1DayLOSWS_Object = MibTableColumn
hdsl2ShdslEndpointCurr1DayLOSWS = _Hdsl2ShdslEndpointCurr1DayLOSWS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 19),
    _Hdsl2ShdslEndpointCurr1DayLOSWS_Type()
)
hdsl2ShdslEndpointCurr1DayLOSWS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayLOSWS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayLOSWS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayLOSWS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayLOSWS.setDescription("Count of Loss of Sync Word (LOSW) Seconds during the current day as measured by hdsl2ShdslEndpointCurr1DayTimeElapsed.")
_Hdsl2ShdslEndpointCurr1DayUAS_Type = Hdsl2ShdslPerfCurrDayCount
_Hdsl2ShdslEndpointCurr1DayUAS_Object = MibTableColumn
hdsl2ShdslEndpointCurr1DayUAS = _Hdsl2ShdslEndpointCurr1DayUAS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 20),
    _Hdsl2ShdslEndpointCurr1DayUAS_Type()
)
hdsl2ShdslEndpointCurr1DayUAS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayUAS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayUAS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayUAS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurr1DayUAS.setDescription("Count of Unavailable Seconds (UAS) during the current day as measured by hdsl2ShdslEndpointCurr1DayTimeElapsed.")


class _Hdsl2ShdslEndpointCurrTipRingReversal_Type(Integer32):
    """Custom type hdsl2ShdslEndpointCurrTipRingReversal based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("reversed", 2))
    )


_Hdsl2ShdslEndpointCurrTipRingReversal_Type.__name__ = "Integer32"
_Hdsl2ShdslEndpointCurrTipRingReversal_Object = MibTableColumn
hdsl2ShdslEndpointCurrTipRingReversal = _Hdsl2ShdslEndpointCurrTipRingReversal_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 21),
    _Hdsl2ShdslEndpointCurrTipRingReversal_Type()
)
hdsl2ShdslEndpointCurrTipRingReversal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrTipRingReversal.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrTipRingReversal.setDescription("This object indicates the state of the tip/ring for the wire pair.")


class _Hdsl2ShdslEndpointCurrActivationState_Type(Integer32):
    """Custom type hdsl2ShdslEndpointCurrActivationState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("preActivation", 1),
          ("activation", 2),
          ("data", 3))
    )


_Hdsl2ShdslEndpointCurrActivationState_Type.__name__ = "Integer32"
_Hdsl2ShdslEndpointCurrActivationState_Object = MibTableColumn
hdsl2ShdslEndpointCurrActivationState = _Hdsl2ShdslEndpointCurrActivationState_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 5, 1, 22),
    _Hdsl2ShdslEndpointCurrActivationState_Type()
)
hdsl2ShdslEndpointCurrActivationState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrActivationState.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrActivationState.setReference("ITU-T G.991.2, Section 6.2 PMD Activation Sequence")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrActivationState.setDescription("This object indicates the activation or training state of the wire pair.")
_Hdsl2Shdsl15MinIntervalTable_Object = MibTable
hdsl2Shdsl15MinIntervalTable = _Hdsl2Shdsl15MinIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 6)
)
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalTable.setDescription("This table provides one row for each HDSL2/SHDSL endpoint performance data collection interval. This table contains live data from equipment. As such, it is NOT persistent.")
_Hdsl2Shdsl15MinIntervalEntry_Object = MibTableRow
hdsl2Shdsl15MinIntervalEntry = _Hdsl2Shdsl15MinIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 6, 1)
)
hdsl2Shdsl15MinIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointSide"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointWirePair"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl15MinIntervalNumber"),
)
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalEntry.setDescription("An entry in the hdsl2Shdsl15MinIntervalTable.")


class _Hdsl2Shdsl15MinIntervalNumber_Type(Unsigned32):
    """Custom type hdsl2Shdsl15MinIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_Hdsl2Shdsl15MinIntervalNumber_Type.__name__ = "Unsigned32"
_Hdsl2Shdsl15MinIntervalNumber_Object = MibTableColumn
hdsl2Shdsl15MinIntervalNumber = _Hdsl2Shdsl15MinIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 6, 1, 1),
    _Hdsl2Shdsl15MinIntervalNumber_Type()
)
hdsl2Shdsl15MinIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalNumber.setDescription("Performance Data Interval number. Interval 1 is the most recent previous interval; interval 96 is 24 hours ago. Intervals 2..96 are optional.")
_Hdsl2Shdsl15MinIntervalES_Type = PerfIntervalCount
_Hdsl2Shdsl15MinIntervalES_Object = MibTableColumn
hdsl2Shdsl15MinIntervalES = _Hdsl2Shdsl15MinIntervalES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 6, 1, 2),
    _Hdsl2Shdsl15MinIntervalES_Type()
)
hdsl2Shdsl15MinIntervalES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalES.setDescription("Count of Errored Seconds (ES) during the interval.")
_Hdsl2Shdsl15MinIntervalSES_Type = PerfIntervalCount
_Hdsl2Shdsl15MinIntervalSES_Object = MibTableColumn
hdsl2Shdsl15MinIntervalSES = _Hdsl2Shdsl15MinIntervalSES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 6, 1, 3),
    _Hdsl2Shdsl15MinIntervalSES_Type()
)
hdsl2Shdsl15MinIntervalSES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalSES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalSES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalSES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalSES.setDescription("Count of Severely Errored Seconds (SES) during the interval.")
_Hdsl2Shdsl15MinIntervalCRCanomalies_Type = PerfIntervalCount
_Hdsl2Shdsl15MinIntervalCRCanomalies_Object = MibTableColumn
hdsl2Shdsl15MinIntervalCRCanomalies = _Hdsl2Shdsl15MinIntervalCRCanomalies_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 6, 1, 4),
    _Hdsl2Shdsl15MinIntervalCRCanomalies_Type()
)
hdsl2Shdsl15MinIntervalCRCanomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalCRCanomalies.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalCRCanomalies.setUnits("detected CRC Anomalies")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalCRCanomalies.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalCRCanomalies.setDescription("Count of CRC anomalies during the interval.")
_Hdsl2Shdsl15MinIntervalLOSWS_Type = PerfIntervalCount
_Hdsl2Shdsl15MinIntervalLOSWS_Object = MibTableColumn
hdsl2Shdsl15MinIntervalLOSWS = _Hdsl2Shdsl15MinIntervalLOSWS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 6, 1, 5),
    _Hdsl2Shdsl15MinIntervalLOSWS_Type()
)
hdsl2Shdsl15MinIntervalLOSWS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalLOSWS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalLOSWS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalLOSWS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalLOSWS.setDescription("Count of Loss of Sync Word (LOSW) Seconds during the interval.")
_Hdsl2Shdsl15MinIntervalUAS_Type = PerfIntervalCount
_Hdsl2Shdsl15MinIntervalUAS_Object = MibTableColumn
hdsl2Shdsl15MinIntervalUAS = _Hdsl2Shdsl15MinIntervalUAS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 6, 1, 6),
    _Hdsl2Shdsl15MinIntervalUAS_Type()
)
hdsl2Shdsl15MinIntervalUAS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalUAS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalUAS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalUAS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalUAS.setDescription("Count of Unavailable Seconds (UAS) during the interval.")
_Hdsl2Shdsl1DayIntervalTable_Object = MibTable
hdsl2Shdsl1DayIntervalTable = _Hdsl2Shdsl1DayIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7)
)
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalTable.setDescription("This table provides one row for each HDSL2/SHDSL endpoint performance data collection interval. This table contains live data from equipment. As such, it is NOT persistent.")
_Hdsl2Shdsl1DayIntervalEntry_Object = MibTableRow
hdsl2Shdsl1DayIntervalEntry = _Hdsl2Shdsl1DayIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7, 1)
)
hdsl2Shdsl1DayIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointSide"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointWirePair"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalNumber"),
)
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalEntry.setDescription("An entry in the hdsl2Shdsl1DayIntervalTable.")


class _Hdsl2Shdsl1DayIntervalNumber_Type(Unsigned32):
    """Custom type hdsl2Shdsl1DayIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_Hdsl2Shdsl1DayIntervalNumber_Type.__name__ = "Unsigned32"
_Hdsl2Shdsl1DayIntervalNumber_Object = MibTableColumn
hdsl2Shdsl1DayIntervalNumber = _Hdsl2Shdsl1DayIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7, 1, 1),
    _Hdsl2Shdsl1DayIntervalNumber_Type()
)
hdsl2Shdsl1DayIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalNumber.setDescription("History Data Interval number. Interval 1 is the most recent previous day; interval 30 is 30 days ago. Intervals 2..30 are optional.")
_Hdsl2Shdsl1DayIntervalMoniSecs_Type = Hdsl2ShdslPerfTimeElapsed
_Hdsl2Shdsl1DayIntervalMoniSecs_Object = MibTableColumn
hdsl2Shdsl1DayIntervalMoniSecs = _Hdsl2Shdsl1DayIntervalMoniSecs_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7, 1, 2),
    _Hdsl2Shdsl1DayIntervalMoniSecs_Type()
)
hdsl2Shdsl1DayIntervalMoniSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalMoniSecs.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalMoniSecs.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalMoniSecs.setDescription("The amount of time in the 1-day interval over which the performance monitoring information is actually counted. This value will be the same as the interval duration except in a situation where performance monitoring data could not be collected for any reason.")
_Hdsl2Shdsl1DayIntervalES_Type = Hdsl2Shdsl1DayIntervalCount
_Hdsl2Shdsl1DayIntervalES_Object = MibTableColumn
hdsl2Shdsl1DayIntervalES = _Hdsl2Shdsl1DayIntervalES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7, 1, 3),
    _Hdsl2Shdsl1DayIntervalES_Type()
)
hdsl2Shdsl1DayIntervalES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalES.setDescription("Count of Errored Seconds (ES) during the 1-day interval as measured by hdsl2Shdsl1DayIntervalMoniSecs.")
_Hdsl2Shdsl1DayIntervalSES_Type = Hdsl2Shdsl1DayIntervalCount
_Hdsl2Shdsl1DayIntervalSES_Object = MibTableColumn
hdsl2Shdsl1DayIntervalSES = _Hdsl2Shdsl1DayIntervalSES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7, 1, 4),
    _Hdsl2Shdsl1DayIntervalSES_Type()
)
hdsl2Shdsl1DayIntervalSES.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalSES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalSES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalSES.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalSES.setDescription("Count of Severely Errored Seconds (SES) during the 1-day interval as measured by hdsl2Shdsl1DayIntervalMoniSecs.")
_Hdsl2Shdsl1DayIntervalCRCanomalies_Type = Hdsl2Shdsl1DayIntervalCount
_Hdsl2Shdsl1DayIntervalCRCanomalies_Object = MibTableColumn
hdsl2Shdsl1DayIntervalCRCanomalies = _Hdsl2Shdsl1DayIntervalCRCanomalies_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7, 1, 5),
    _Hdsl2Shdsl1DayIntervalCRCanomalies_Type()
)
hdsl2Shdsl1DayIntervalCRCanomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalCRCanomalies.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalCRCanomalies.setUnits("detected CRC Anomalies")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalCRCanomalies.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalCRCanomalies.setDescription("Count of CRC anomalies during the 1-day interval as measured by hdsl2Shdsl1DayIntervalMoniSecs.")
_Hdsl2Shdsl1DayIntervalLOSWS_Type = Hdsl2Shdsl1DayIntervalCount
_Hdsl2Shdsl1DayIntervalLOSWS_Object = MibTableColumn
hdsl2Shdsl1DayIntervalLOSWS = _Hdsl2Shdsl1DayIntervalLOSWS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7, 1, 6),
    _Hdsl2Shdsl1DayIntervalLOSWS_Type()
)
hdsl2Shdsl1DayIntervalLOSWS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalLOSWS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalLOSWS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalLOSWS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalLOSWS.setDescription("Count of Loss of Sync Word (LOSW) Seconds during the 1-day interval as measured by hdsl2Shdsl1DayIntervalMoniSecs.")
_Hdsl2Shdsl1DayIntervalUAS_Type = Hdsl2Shdsl1DayIntervalCount
_Hdsl2Shdsl1DayIntervalUAS_Object = MibTableColumn
hdsl2Shdsl1DayIntervalUAS = _Hdsl2Shdsl1DayIntervalUAS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 7, 1, 7),
    _Hdsl2Shdsl1DayIntervalUAS_Type()
)
hdsl2Shdsl1DayIntervalUAS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalUAS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalUAS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalUAS.setReference("HDSL2 Section 7.5.3.7; SHDSL Section 9.5.5.7")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalUAS.setDescription("Count of Unavailable Seconds (UAS) during the 1-day interval as measured by hdsl2Shdsl1DayIntervalMoniSecs.")
_Hdsl2ShdslEndpointMaintTable_Object = MibTable
hdsl2ShdslEndpointMaintTable = _Hdsl2ShdslEndpointMaintTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 8)
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointMaintTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointMaintTable.setDescription("This table supports maintenance operations (e.g., loopbacks) to be performed on HDSL2/SHDSL segment endpoints. This table contains live data from equipment. As such, it is NOT persistent.")
_Hdsl2ShdslEndpointMaintEntry_Object = MibTableRow
hdsl2ShdslEndpointMaintEntry = _Hdsl2ShdslEndpointMaintEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 8, 1)
)
hdsl2ShdslEndpointMaintEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointSide"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointMaintEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointMaintEntry.setDescription("An entry in the hdsl2ShdslEndpointMaintTable. Each entry corresponds to a single segment endpoint and is indexed by the ifIndex of the HDSL2/SHDSL line, the UnitId of the associated unit, and the side of the unit.")


class _Hdsl2ShdslMaintLoopbackConfig_Type(Integer32):
    """Custom type hdsl2ShdslMaintLoopbackConfig based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noLoopback", 1),
          ("normalLoopback", 2),
          ("specialLoopback", 3))
    )


_Hdsl2ShdslMaintLoopbackConfig_Type.__name__ = "Integer32"
_Hdsl2ShdslMaintLoopbackConfig_Object = MibTableColumn
hdsl2ShdslMaintLoopbackConfig = _Hdsl2ShdslMaintLoopbackConfig_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 8, 1, 1),
    _Hdsl2ShdslMaintLoopbackConfig_Type()
)
hdsl2ShdslMaintLoopbackConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintLoopbackConfig.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintLoopbackConfig.setDescription("This object controls configuration of loopbacks for the associated segment endpoint. The status of the loopback is obtained via the hdsl2ShdslEndpointCurrStatus object.")


class _Hdsl2ShdslMaintTipRingReversal_Type(Integer32):
    """Custom type hdsl2ShdslMaintTipRingReversal based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("reversed", 2))
    )


_Hdsl2ShdslMaintTipRingReversal_Type.__name__ = "Integer32"
_Hdsl2ShdslMaintTipRingReversal_Object = MibTableColumn
hdsl2ShdslMaintTipRingReversal = _Hdsl2ShdslMaintTipRingReversal_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 8, 1, 2),
    _Hdsl2ShdslMaintTipRingReversal_Type()
)
hdsl2ShdslMaintTipRingReversal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintTipRingReversal.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintTipRingReversal.setDescription("This object indicates the state of the tip/ring pair at the associated segment endpoint.")


class _Hdsl2ShdslMaintPowerBackOff_Type(Integer32):
    """Custom type hdsl2ShdslMaintPowerBackOff based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("default", 1),
          ("enhanced", 2))
    )


_Hdsl2ShdslMaintPowerBackOff_Type.__name__ = "Integer32"
_Hdsl2ShdslMaintPowerBackOff_Object = MibTableColumn
hdsl2ShdslMaintPowerBackOff = _Hdsl2ShdslMaintPowerBackOff_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 8, 1, 3),
    _Hdsl2ShdslMaintPowerBackOff_Type()
)
hdsl2ShdslMaintPowerBackOff.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintPowerBackOff.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintPowerBackOff.setDescription("This object configures the receiver at the associated segment endpoint to operate in default or enhanced power backoff mode.")


class _Hdsl2ShdslMaintSoftRestart_Type(Integer32):
    """Custom type hdsl2ShdslMaintSoftRestart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ready", 1),
          ("restart", 2))
    )


_Hdsl2ShdslMaintSoftRestart_Type.__name__ = "Integer32"
_Hdsl2ShdslMaintSoftRestart_Object = MibTableColumn
hdsl2ShdslMaintSoftRestart = _Hdsl2ShdslMaintSoftRestart_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 8, 1, 4),
    _Hdsl2ShdslMaintSoftRestart_Type()
)
hdsl2ShdslMaintSoftRestart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintSoftRestart.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintSoftRestart.setDescription("This object enables the manager to trigger a soft restart of the modem at the associated segment endpoint. The manager may only set this object to the 'restart(2)' value, which initiates a restart. The agent will perform a restart after approximately 5 seconds. Following the 5 second period, the agent will restore the object to the 'ready(1)' state.")
_Hdsl2ShdslUnitMaintTable_Object = MibTable
hdsl2ShdslUnitMaintTable = _Hdsl2ShdslUnitMaintTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 9)
)
if mibBuilder.loadTexts:
    hdsl2ShdslUnitMaintTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslUnitMaintTable.setDescription("This table supports maintenance operations for units in a HDSL2/SHDSL line. Entries in this table MUST be maintained in a persistent manner.")
_Hdsl2ShdslUnitMaintEntry_Object = MibTableRow
hdsl2ShdslUnitMaintEntry = _Hdsl2ShdslUnitMaintEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 9, 1)
)
hdsl2ShdslUnitMaintEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvIndex"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslUnitMaintEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslUnitMaintEntry.setDescription("An entry in the hdsl2ShdslUnitMaintTable. Each entry corresponds to a single unit and is indexed by the ifIndex of the HDSL2/SHDSL line and the UnitId of the associated unit.")


class _Hdsl2ShdslMaintLoopbackTimeout_Type(Integer32):
    """Custom type hdsl2ShdslMaintLoopbackTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_Hdsl2ShdslMaintLoopbackTimeout_Type.__name__ = "Integer32"
_Hdsl2ShdslMaintLoopbackTimeout_Object = MibTableColumn
hdsl2ShdslMaintLoopbackTimeout = _Hdsl2ShdslMaintLoopbackTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 9, 1, 1),
    _Hdsl2ShdslMaintLoopbackTimeout_Type()
)
hdsl2ShdslMaintLoopbackTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintLoopbackTimeout.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintLoopbackTimeout.setUnits("minutes")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintLoopbackTimeout.setDescription("This object configures the timeout value for loopbacks initiated at segments endpoints contained in the associated unit. A value of 0 disables the timeout.")


class _Hdsl2ShdslMaintUnitPowerSource_Type(Integer32):
    """Custom type hdsl2ShdslMaintUnitPowerSource based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("local", 1),
          ("span", 2))
    )


_Hdsl2ShdslMaintUnitPowerSource_Type.__name__ = "Integer32"
_Hdsl2ShdslMaintUnitPowerSource_Object = MibTableColumn
hdsl2ShdslMaintUnitPowerSource = _Hdsl2ShdslMaintUnitPowerSource_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 9, 1, 2),
    _Hdsl2ShdslMaintUnitPowerSource_Type()
)
hdsl2ShdslMaintUnitPowerSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintUnitPowerSource.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintUnitPowerSource.setDescription("This object indicates the DC power source being used by the associated unit.")
_Hdsl2ShdslSpanConfProfileTable_Object = MibTable
hdsl2ShdslSpanConfProfileTable = _Hdsl2ShdslSpanConfProfileTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10)
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileTable.setDescription("This table supports definitions of span configuration profiles for SHDSL lines. HDSL2 does not support these configuration options. This table MUST be maintained in a persistent manner.")
_Hdsl2ShdslSpanConfProfileEntry_Object = MibTableRow
hdsl2ShdslSpanConfProfileEntry = _Hdsl2ShdslSpanConfProfileEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1)
)
hdsl2ShdslSpanConfProfileEntry.setIndexNames(
    (1, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfProfileName"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileEntry.setDescription("Each entry corresponds to a single span configuration profile. Each profile contains a set of span configuration parameters. The configuration parameters in a profile are applied to those lines referencing that profile (see the hdsl2ShdslSpanConfProfile object). Profiles may be created/deleted using the row creation/deletion mechanism via hdsl2ShdslSpanConfProfileRowStatus. If an active entry is referenced in hdsl2ShdslSpanConfProfile, the entry MUST remain active until all references are removed.")


class _Hdsl2ShdslSpanConfProfileName_Type(SnmpAdminString):
    """Custom type hdsl2ShdslSpanConfProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_Hdsl2ShdslSpanConfProfileName_Type.__name__ = "SnmpAdminString"
_Hdsl2ShdslSpanConfProfileName_Object = MibTableColumn
hdsl2ShdslSpanConfProfileName = _Hdsl2ShdslSpanConfProfileName_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 1),
    _Hdsl2ShdslSpanConfProfileName_Type()
)
hdsl2ShdslSpanConfProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileName.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileName.setDescription("This object is the unique index associated with this profile. Entries in this table are referenced via the object hdsl2ShdslSpanConfProfile in Hdsl2ShdslSpanConfEntry.")


class _Hdsl2ShdslSpanConfWireInterface_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfWireInterface based on Integer32"""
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
        *(("twoWire", 1),
          ("fourWire", 2),
          ("sixWire", 3),
          ("eightWire", 4))
    )


_Hdsl2ShdslSpanConfWireInterface_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfWireInterface_Object = MibTableColumn
hdsl2ShdslSpanConfWireInterface = _Hdsl2ShdslSpanConfWireInterface_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 2),
    _Hdsl2ShdslSpanConfWireInterface_Type()
)
hdsl2ShdslSpanConfWireInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfWireInterface.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfWireInterface.setDescription("This object configures the two-wire or optional four-wire, six-wire, or eight-wire operation for SHDSL lines.")


class _Hdsl2ShdslSpanConfMinLineRate_Type(Unsigned32):
    """Custom type hdsl2ShdslSpanConfMinLineRate based on Unsigned32"""
    defaultValue = 1552000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Hdsl2ShdslSpanConfMinLineRate_Type.__name__ = "Unsigned32"
_Hdsl2ShdslSpanConfMinLineRate_Object = MibTableColumn
hdsl2ShdslSpanConfMinLineRate = _Hdsl2ShdslSpanConfMinLineRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 3),
    _Hdsl2ShdslSpanConfMinLineRate_Type()
)
hdsl2ShdslSpanConfMinLineRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfMinLineRate.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfMinLineRate.setUnits("bps")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfMinLineRate.setDescription("This object configures the minimum transmission rate for the associated SHDSL Line in bits-per-second (bps) and includes both payload (user data) and any applicable framing overhead. If the minimum line rate equals the maximum line rate (hdsl2ShdslSpanMaxLineRate), the line rate is considered 'fixed'. If the minimum line rate is less than the maximum line rate, the line rate is considered 'rate-adaptive'.")


class _Hdsl2ShdslSpanConfMaxLineRate_Type(Unsigned32):
    """Custom type hdsl2ShdslSpanConfMaxLineRate based on Unsigned32"""
    defaultValue = 1552000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Hdsl2ShdslSpanConfMaxLineRate_Type.__name__ = "Unsigned32"
_Hdsl2ShdslSpanConfMaxLineRate_Object = MibTableColumn
hdsl2ShdslSpanConfMaxLineRate = _Hdsl2ShdslSpanConfMaxLineRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 4),
    _Hdsl2ShdslSpanConfMaxLineRate_Type()
)
hdsl2ShdslSpanConfMaxLineRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfMaxLineRate.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfMaxLineRate.setUnits("bps")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfMaxLineRate.setDescription("This object configures the maximum transmission rate for the associated SHDSL Line in bits-per-second (bps) and includes both payload (user data) and any applicable framing overhead. If the minimum line rate equals the maximum line rate (hdsl2ShdslSpanMaxLineRate), the line rate is considered 'fixed'. If the minimum line rate is less than the maximum line rate, the line rate is considered 'rate-adaptive'.")


class _Hdsl2ShdslSpanConfPSD_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfPSD based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("symmetric", 1),
          ("asymmetric", 2))
    )


_Hdsl2ShdslSpanConfPSD_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfPSD_Object = MibTableColumn
hdsl2ShdslSpanConfPSD = _Hdsl2ShdslSpanConfPSD_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 5),
    _Hdsl2ShdslSpanConfPSD_Type()
)
hdsl2ShdslSpanConfPSD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfPSD.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfPSD.setDescription("This object configures use of symmetric/asymmetric PSD (Power Spectral Density) Mask for the associated SHDSL Line. Support for symmetric PSD is mandatory for all supported data rates. Support for asymmetric PSD is optional.")


class _Hdsl2ShdslSpanConfTransmissionMode_Type(Hdsl2ShdslTransmissionModeType):
    """Custom type hdsl2ShdslSpanConfTransmissionMode based on Hdsl2ShdslTransmissionModeType"""
    defaultBinValue = "1"


_Hdsl2ShdslSpanConfTransmissionMode_Type.__name__ = "Hdsl2ShdslTransmissionModeType"
_Hdsl2ShdslSpanConfTransmissionMode_Object = MibTableColumn
hdsl2ShdslSpanConfTransmissionMode = _Hdsl2ShdslSpanConfTransmissionMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 6),
    _Hdsl2ShdslSpanConfTransmissionMode_Type()
)
hdsl2ShdslSpanConfTransmissionMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfTransmissionMode.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfTransmissionMode.setDescription("This object specifies the regional setting for the SHDSL line.")


class _Hdsl2ShdslSpanConfRemoteEnabled_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfRemoteEnabled based on Integer32"""
    defaultValue = 1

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


_Hdsl2ShdslSpanConfRemoteEnabled_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfRemoteEnabled_Object = MibTableColumn
hdsl2ShdslSpanConfRemoteEnabled = _Hdsl2ShdslSpanConfRemoteEnabled_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 7),
    _Hdsl2ShdslSpanConfRemoteEnabled_Type()
)
hdsl2ShdslSpanConfRemoteEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfRemoteEnabled.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfRemoteEnabled.setDescription("This object enables/disables support for remote management of the units in an SHDSL line from the STU-R via the EOC.")


class _Hdsl2ShdslSpanConfPowerFeeding_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfPowerFeeding based on Integer32"""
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
        *(("noPower", 1),
          ("powerFeed", 2),
          ("wettingCurrent", 3))
    )


_Hdsl2ShdslSpanConfPowerFeeding_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfPowerFeeding_Object = MibTableColumn
hdsl2ShdslSpanConfPowerFeeding = _Hdsl2ShdslSpanConfPowerFeeding_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 8),
    _Hdsl2ShdslSpanConfPowerFeeding_Type()
)
hdsl2ShdslSpanConfPowerFeeding.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfPowerFeeding.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfPowerFeeding.setDescription("This object enables/disables support for optional power feeding in an SHDSL line.")


class _Hdsl2ShdslSpanConfCurrCondTargetMarginDown_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfCurrCondTargetMarginDown based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-10, 21),
    )


_Hdsl2ShdslSpanConfCurrCondTargetMarginDown_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfCurrCondTargetMarginDown_Object = MibTableColumn
hdsl2ShdslSpanConfCurrCondTargetMarginDown = _Hdsl2ShdslSpanConfCurrCondTargetMarginDown_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 9),
    _Hdsl2ShdslSpanConfCurrCondTargetMarginDown_Type()
)
hdsl2ShdslSpanConfCurrCondTargetMarginDown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfCurrCondTargetMarginDown.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfCurrCondTargetMarginDown.setUnits("dB")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfCurrCondTargetMarginDown.setDescription("This object specifies the downstream current condition target SNR margin for an SHDSL line. The SNR margin is the difference between the desired SNR and the actual SNR. Target SNR margin is the desired SNR margin for a unit.")


class _Hdsl2ShdslSpanConfWorstCaseTargetMarginDown_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfWorstCaseTargetMarginDown based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-10, 21),
    )


_Hdsl2ShdslSpanConfWorstCaseTargetMarginDown_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfWorstCaseTargetMarginDown_Object = MibTableColumn
hdsl2ShdslSpanConfWorstCaseTargetMarginDown = _Hdsl2ShdslSpanConfWorstCaseTargetMarginDown_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 10),
    _Hdsl2ShdslSpanConfWorstCaseTargetMarginDown_Type()
)
hdsl2ShdslSpanConfWorstCaseTargetMarginDown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfWorstCaseTargetMarginDown.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfWorstCaseTargetMarginDown.setUnits("dB")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfWorstCaseTargetMarginDown.setDescription("This object specifies the downstream worst-case target SNR margin for an SHDSL line. The SNR margin is the difference between the desired SNR and the actual SNR. Target SNR margin is the desired SNR margin for a unit.")


class _Hdsl2ShdslSpanConfCurrCondTargetMarginUp_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfCurrCondTargetMarginUp based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-10, 21),
    )


_Hdsl2ShdslSpanConfCurrCondTargetMarginUp_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfCurrCondTargetMarginUp_Object = MibTableColumn
hdsl2ShdslSpanConfCurrCondTargetMarginUp = _Hdsl2ShdslSpanConfCurrCondTargetMarginUp_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 11),
    _Hdsl2ShdslSpanConfCurrCondTargetMarginUp_Type()
)
hdsl2ShdslSpanConfCurrCondTargetMarginUp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfCurrCondTargetMarginUp.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfCurrCondTargetMarginUp.setUnits("dB")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfCurrCondTargetMarginUp.setDescription("This object specifies the upstream current-condition target SNR margin for an SHDSL line. The SNR margin is the difference between the desired SNR and the actual SNR. Target SNR margin is the desired SNR margin for a unit.")


class _Hdsl2ShdslSpanConfWorstCaseTargetMarginUp_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfWorstCaseTargetMarginUp based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-10, 21),
    )


_Hdsl2ShdslSpanConfWorstCaseTargetMarginUp_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfWorstCaseTargetMarginUp_Object = MibTableColumn
hdsl2ShdslSpanConfWorstCaseTargetMarginUp = _Hdsl2ShdslSpanConfWorstCaseTargetMarginUp_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 12),
    _Hdsl2ShdslSpanConfWorstCaseTargetMarginUp_Type()
)
hdsl2ShdslSpanConfWorstCaseTargetMarginUp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfWorstCaseTargetMarginUp.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfWorstCaseTargetMarginUp.setUnits("dB")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfWorstCaseTargetMarginUp.setDescription("This object specifies the upstream worst-case target SNR margin for an SHDSL line. The SNR margin is the difference between the desired SNR and the actual SNR. Target SNR margin is the desired SNR margin for a unit.")


class _Hdsl2ShdslSpanConfUsedTargetMargins_Type(Bits):
    """Custom type hdsl2ShdslSpanConfUsedTargetMargins based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("currCondDown", 0),
          ("worstCaseDown", 1),
          ("currCondUp", 2),
          ("worstCaseUp", 3))
    )

_Hdsl2ShdslSpanConfUsedTargetMargins_Type.__name__ = "Bits"
_Hdsl2ShdslSpanConfUsedTargetMargins_Object = MibTableColumn
hdsl2ShdslSpanConfUsedTargetMargins = _Hdsl2ShdslSpanConfUsedTargetMargins_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 13),
    _Hdsl2ShdslSpanConfUsedTargetMargins_Type()
)
hdsl2ShdslSpanConfUsedTargetMargins.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfUsedTargetMargins.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfUsedTargetMargins.setDescription("Indicates whether a target SNR margin is enabled or disabled. This is a bit-map of possible settings. The various bit positions are as follows: currCondDown - current-condition downstream target SNR margin enabled worstCaseDown - worst-case downstream target SNR margin enabled currCondUp - current-condition upstream target SNR margin enabled worstCaseUp - worst-case upstream target SNR margin enabled.")


class _Hdsl2ShdslSpanConfReferenceClock_Type(Hdsl2ShdslClockReferenceType):
    """Custom type hdsl2ShdslSpanConfReferenceClock based on Hdsl2ShdslClockReferenceType"""
    defaultValue = 1


_Hdsl2ShdslSpanConfReferenceClock_Type.__name__ = "Hdsl2ShdslClockReferenceType"
_Hdsl2ShdslSpanConfReferenceClock_Object = MibTableColumn
hdsl2ShdslSpanConfReferenceClock = _Hdsl2ShdslSpanConfReferenceClock_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 14),
    _Hdsl2ShdslSpanConfReferenceClock_Type()
)
hdsl2ShdslSpanConfReferenceClock.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfReferenceClock.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfReferenceClock.setDescription("This object configures the clock reference for the STU-C in an SHDSL Line.")


class _Hdsl2ShdslSpanConfLineProbeEnable_Type(Integer32):
    """Custom type hdsl2ShdslSpanConfLineProbeEnable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2))
    )


_Hdsl2ShdslSpanConfLineProbeEnable_Type.__name__ = "Integer32"
_Hdsl2ShdslSpanConfLineProbeEnable_Object = MibTableColumn
hdsl2ShdslSpanConfLineProbeEnable = _Hdsl2ShdslSpanConfLineProbeEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 15),
    _Hdsl2ShdslSpanConfLineProbeEnable_Type()
)
hdsl2ShdslSpanConfLineProbeEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfLineProbeEnable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfLineProbeEnable.setDescription("This object enables/disables support for Line Probe of the units in an SHDSL line. When Line Probe is enabled, the system performs Line Probing to find the best possible rate. If Line Probe is disabled, the rate adaptation phase is skipped to shorten set up time.")
_Hdsl2ShdslSpanConfProfileRowStatus_Type = RowStatus
_Hdsl2ShdslSpanConfProfileRowStatus_Object = MibTableColumn
hdsl2ShdslSpanConfProfileRowStatus = _Hdsl2ShdslSpanConfProfileRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 10, 1, 16),
    _Hdsl2ShdslSpanConfProfileRowStatus_Type()
)
hdsl2ShdslSpanConfProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileRowStatus.setDescription("This object controls creation/deletion of the associated entry in this table per the semantics of RowStatus. If an active entry is referenced in hdsl2ShdslSpanConfProfile, the entry MUST remain active until all references are removed.")
_Hdsl2ShdslEndpointAlarmConfProfileTable_Object = MibTable
hdsl2ShdslEndpointAlarmConfProfileTable = _Hdsl2ShdslEndpointAlarmConfProfileTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11)
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfileTable.setDescription("This table supports definitions of alarm configuration profiles for HDSL2/SHDSL segment endpoints. This table MUST be maintained in a persistent manner.")
_Hdsl2ShdslEndpointAlarmConfProfileEntry_Object = MibTableRow
hdsl2ShdslEndpointAlarmConfProfileEntry = _Hdsl2ShdslEndpointAlarmConfProfileEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1)
)
hdsl2ShdslEndpointAlarmConfProfileEntry.setIndexNames(
    (1, "HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointAlarmConfProfileName"),
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfileEntry.setDescription("Each entry corresponds to a single alarm configuration profile. Each profile contains a set of parameters for setting alarm thresholds for various performance attributes monitored at HDSL2/SHDSL segment endpoints. Profiles may be created/deleted using the row creation/deletion mechanism via hdsl2ShdslEndpointAlarmConfProfileRowStatus. If an active entry is referenced in either hdsl2ShdslSpanConfAlarmProfile or hdsl2ShdslEndpointAlarmConfProfile, the entry MUST remain active until all references are removed.")


class _Hdsl2ShdslEndpointAlarmConfProfileName_Type(SnmpAdminString):
    """Custom type hdsl2ShdslEndpointAlarmConfProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_Hdsl2ShdslEndpointAlarmConfProfileName_Type.__name__ = "SnmpAdminString"
_Hdsl2ShdslEndpointAlarmConfProfileName_Object = MibTableColumn
hdsl2ShdslEndpointAlarmConfProfileName = _Hdsl2ShdslEndpointAlarmConfProfileName_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 1),
    _Hdsl2ShdslEndpointAlarmConfProfileName_Type()
)
hdsl2ShdslEndpointAlarmConfProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfileName.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfileName.setDescription("This object is the unique index associated with this profile.")


class _Hdsl2ShdslEndpointThreshLoopAttenuation_Type(Integer32):
    """Custom type hdsl2ShdslEndpointThreshLoopAttenuation based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-127, 128),
    )


_Hdsl2ShdslEndpointThreshLoopAttenuation_Type.__name__ = "Integer32"
_Hdsl2ShdslEndpointThreshLoopAttenuation_Object = MibTableColumn
hdsl2ShdslEndpointThreshLoopAttenuation = _Hdsl2ShdslEndpointThreshLoopAttenuation_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 2),
    _Hdsl2ShdslEndpointThreshLoopAttenuation_Type()
)
hdsl2ShdslEndpointThreshLoopAttenuation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshLoopAttenuation.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshLoopAttenuation.setUnits("dB")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshLoopAttenuation.setDescription("This object configures the loop attenuation alarm threshold. When the current value of hdsl2ShdslEndpointCurrAtn reaches or exceeds this threshold, an hdsl2ShdslLoopAttenCrossing MAY be generated.")


class _Hdsl2ShdslEndpointThreshSNRMargin_Type(Integer32):
    """Custom type hdsl2ShdslEndpointThreshSNRMargin based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-127, 128),
    )


_Hdsl2ShdslEndpointThreshSNRMargin_Type.__name__ = "Integer32"
_Hdsl2ShdslEndpointThreshSNRMargin_Object = MibTableColumn
hdsl2ShdslEndpointThreshSNRMargin = _Hdsl2ShdslEndpointThreshSNRMargin_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 3),
    _Hdsl2ShdslEndpointThreshSNRMargin_Type()
)
hdsl2ShdslEndpointThreshSNRMargin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshSNRMargin.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshSNRMargin.setUnits("dB")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshSNRMargin.setDescription("This object configures the SNR margin alarm threshold. When the current value of hdsl2ShdslEndpointCurrSnrMgn reaches or drops below this threshold, a hdsl2ShdslSNRMarginCrossing MAY be generated.")


class _Hdsl2ShdslEndpointThreshES_Type(Hdsl2ShdslPerfIntervalThreshold):
    """Custom type hdsl2ShdslEndpointThreshES based on Hdsl2ShdslPerfIntervalThreshold"""
    defaultValue = 0


_Hdsl2ShdslEndpointThreshES_Type.__name__ = "Hdsl2ShdslPerfIntervalThreshold"
_Hdsl2ShdslEndpointThreshES_Object = MibTableColumn
hdsl2ShdslEndpointThreshES = _Hdsl2ShdslEndpointThreshES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 4),
    _Hdsl2ShdslEndpointThreshES_Type()
)
hdsl2ShdslEndpointThreshES.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshES.setDescription("This object configures the threshold for the number of Errored Seconds (ES) within any given 15-minute performance data collection interval. If the value of Errored Seconds in a particular 15-minute collection interval reaches/ exceeds this value, an hdsl2ShdslPerfESThresh MAY be generated. At most, one notification will be sent per interval per endpoint.")


class _Hdsl2ShdslEndpointThreshSES_Type(Hdsl2ShdslPerfIntervalThreshold):
    """Custom type hdsl2ShdslEndpointThreshSES based on Hdsl2ShdslPerfIntervalThreshold"""
    defaultValue = 0


_Hdsl2ShdslEndpointThreshSES_Type.__name__ = "Hdsl2ShdslPerfIntervalThreshold"
_Hdsl2ShdslEndpointThreshSES_Object = MibTableColumn
hdsl2ShdslEndpointThreshSES = _Hdsl2ShdslEndpointThreshSES_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 5),
    _Hdsl2ShdslEndpointThreshSES_Type()
)
hdsl2ShdslEndpointThreshSES.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshSES.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshSES.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshSES.setDescription("This object configures the threshold for the number of Severely Errored Seconds (SES) within any given 15-minute performance data collection interval. If the value of Severely Errored Seconds in a particular 15-minute collection interval reaches/exceeds this value, an hdsl2ShdslPerfSESThresh MAY be generated. At most, one notification will be sent per interval per endpoint.")


class _Hdsl2ShdslEndpointThreshCRCanomalies_Type(Integer32):
    """Custom type hdsl2ShdslEndpointThreshCRCanomalies based on Integer32"""
    defaultValue = 0


_Hdsl2ShdslEndpointThreshCRCanomalies_Type.__name__ = "Integer32"
_Hdsl2ShdslEndpointThreshCRCanomalies_Object = MibTableColumn
hdsl2ShdslEndpointThreshCRCanomalies = _Hdsl2ShdslEndpointThreshCRCanomalies_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 6),
    _Hdsl2ShdslEndpointThreshCRCanomalies_Type()
)
hdsl2ShdslEndpointThreshCRCanomalies.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshCRCanomalies.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshCRCanomalies.setUnits("detected CRC Anomalies")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshCRCanomalies.setDescription("This object configures the threshold for the number of CRC anomalies within any given 15-minute performance data collection interval. If the value of CRC anomalies in a particular 15-minute collection interval reaches/exceeds this value, an hdsl2ShdslPerfCRCanomaliesThresh MAY be generated. At most, one notification will be sent per interval per endpoint.")


class _Hdsl2ShdslEndpointThreshLOSWS_Type(Hdsl2ShdslPerfIntervalThreshold):
    """Custom type hdsl2ShdslEndpointThreshLOSWS based on Hdsl2ShdslPerfIntervalThreshold"""
    defaultValue = 0


_Hdsl2ShdslEndpointThreshLOSWS_Type.__name__ = "Hdsl2ShdslPerfIntervalThreshold"
_Hdsl2ShdslEndpointThreshLOSWS_Object = MibTableColumn
hdsl2ShdslEndpointThreshLOSWS = _Hdsl2ShdslEndpointThreshLOSWS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 7),
    _Hdsl2ShdslEndpointThreshLOSWS_Type()
)
hdsl2ShdslEndpointThreshLOSWS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshLOSWS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshLOSWS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshLOSWS.setDescription("This object configures the threshold for the number of Loss of Sync Word (LOSW) Seconds within any given 15-minute performance data collection interval. If the value of LOSW in a particular 15-minute collection interval reaches/exceeds this value, an hdsl2ShdslPerfLOSWSThresh MAY be generated. At most, one notification will be sent per interval per endpoint.")


class _Hdsl2ShdslEndpointThreshUAS_Type(Hdsl2ShdslPerfIntervalThreshold):
    """Custom type hdsl2ShdslEndpointThreshUAS based on Hdsl2ShdslPerfIntervalThreshold"""
    defaultValue = 0


_Hdsl2ShdslEndpointThreshUAS_Type.__name__ = "Hdsl2ShdslPerfIntervalThreshold"
_Hdsl2ShdslEndpointThreshUAS_Object = MibTableColumn
hdsl2ShdslEndpointThreshUAS = _Hdsl2ShdslEndpointThreshUAS_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 8),
    _Hdsl2ShdslEndpointThreshUAS_Type()
)
hdsl2ShdslEndpointThreshUAS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshUAS.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshUAS.setUnits("seconds")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointThreshUAS.setDescription("This object configures the threshold for the number of Unavailable Seconds (UAS) within any given 15-minute performance data collection interval. If the value of UAS in a particular 15-minute collection interval reaches/exceeds this value, an hdsl2ShdslPerfUASThresh MAY be generated. At most, one notification will be sent per interval per endpoint.")
_Hdsl2ShdslEndpointAlarmConfProfileRowStatus_Type = RowStatus
_Hdsl2ShdslEndpointAlarmConfProfileRowStatus_Object = MibTableColumn
hdsl2ShdslEndpointAlarmConfProfileRowStatus = _Hdsl2ShdslEndpointAlarmConfProfileRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 48, 1, 11, 1, 9),
    _Hdsl2ShdslEndpointAlarmConfProfileRowStatus_Type()
)
hdsl2ShdslEndpointAlarmConfProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfProfileRowStatus.setDescription("This object controls creation/deletion of the associated entry in this table as per the semantics of RowStatus. If an active entry is referenced in either hdsl2ShdslSpanConfAlarmProfile or hdsl2ShdslEndpointAlarmConfProfile, the entry MUST remain active until all references are removed.")
_Hdsl2ShdslConformance_ObjectIdentity = ObjectIdentity
hdsl2ShdslConformance = _Hdsl2ShdslConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 48, 3)
)
_Hdsl2ShdslGroups_ObjectIdentity = ObjectIdentity
hdsl2ShdslGroups = _Hdsl2ShdslGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1)
)
_Hdsl2ShdslCompliances_ObjectIdentity = ObjectIdentity
hdsl2ShdslCompliances = _Hdsl2ShdslCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 2)
)

# Managed Objects groups

hdsl2ShdslSpanConfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 1)
)
hdsl2ShdslSpanConfGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfNumRepeaters"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfProfile"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfAlarmProfile"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfGroup.setDescription("This group supports objects for configuring span-related parameters for HDSL2/SHDSL lines.")

hdsl2ShdslSpanStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 2)
)
hdsl2ShdslSpanStatusGroup.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslStatusNumAvailRepeaters")
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanStatusGroup.setDescription("This group supports objects for retrieving span-related status for HDSL2/SHDSL lines.")

hdsl2ShdslInventoryShdslGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 3)
)
hdsl2ShdslInventoryShdslGroup.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvTransmissionModeCapability")
)
if mibBuilder.loadTexts:
    hdsl2ShdslInventoryShdslGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInventoryShdslGroup.setDescription("This group supports objects for retrieving SHDSL-specific inventory information.")

hdsl2ShdslSpanShdslStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 4)
)
hdsl2ShdslSpanShdslStatusGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslStatusMaxAttainableLineRate"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslStatusActualLineRate"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslStatusTransmissionModeCurrent"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanShdslStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanShdslStatusGroup.setDescription("This group supports objects for retrieving SHDSL-specific span-related status.")

hdsl2ShdslInventoryGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 5)
)
hdsl2ShdslInventoryGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorID"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorModelNumber"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorSerialNumber"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorEOCSoftwareVersion"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvStandardVersion"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorListNumber"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorIssueNumber"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorSoftwareVersion"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvEquipmentCode"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorOther"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslInventoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslInventoryGroup.setDescription("This group supports objects that provide unit inventory information about the units in HDSL2/SHDSL lines.")

hdsl2ShdslEndpointConfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 6)
)
hdsl2ShdslEndpointConfGroup.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrAtn")
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointConfGroup.setDescription("This group supports objects for configuring parameters for segment endpoints in HDSL2/SHDSL lines.")

hdsl2ShdslEndpointCurrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 7)
)
hdsl2ShdslEndpointCurrGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrAtn"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrSnrMgn"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrStatus"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointSES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCRCanomalies"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointLOSWS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointUAS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinTimeElapsed"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinSES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinCRCanomalies"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinLOSWS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinUAS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr1DayTimeElapsed"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr1DayES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr1DaySES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr1DayCRCanomalies"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr1DayLOSWS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr1DayUAS"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointCurrGroup.setDescription("This group supports objects that provide current status and performance measurements relating to segment endpoints in HDSL2/SHDSL lines.")

hdsl2Shdsl15MinIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 8)
)
hdsl2Shdsl15MinIntervalGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl15MinIntervalES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl15MinIntervalSES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl15MinIntervalCRCanomalies"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl15MinIntervalLOSWS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl15MinIntervalUAS"))
)
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl15MinIntervalGroup.setDescription("This group supports objects that maintain historic performance measurements relating to segment endpoints in HDSL2/SHDSL lines in 15-minute intervals.")

hdsl2Shdsl1DayIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 9)
)
hdsl2Shdsl1DayIntervalGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalMoniSecs"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalSES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalCRCanomalies"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalLOSWS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalUAS"))
)
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2Shdsl1DayIntervalGroup.setDescription("This group supports objects that maintain historic performance measurements relating to segment endpoints in HDSL2/SHDSL lines in 1-day intervals.")

hdsl2ShdslMaintenanceGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 10)
)
hdsl2ShdslMaintenanceGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintLoopbackConfig"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintTipRingReversal"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintPowerBackOff"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintSoftRestart"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintLoopbackTimeout"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintUnitPowerSource"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslMaintenanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslMaintenanceGroup.setDescription("This group supports objects that provide support for maintenance actions for HDSL2/SHDSL lines.")

hdsl2ShdslEndpointAlarmConfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 11)
)
hdsl2ShdslEndpointAlarmConfGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointAlarmConfProfile"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshLoopAttenuation"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshSNRMargin"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshSES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshCRCanomalies"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshLOSWS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshUAS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointAlarmConfProfileRowStatus"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslEndpointAlarmConfGroup.setDescription("This group supports objects that allow configuration of alarm thresholds for various performance parameters for HDSL2/SHDSL lines.")

hdsl2ShdslSpanConfProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 13)
)
hdsl2ShdslSpanConfProfileGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfWireInterface"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfMinLineRate"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfMaxLineRate"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfPSD"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfTransmissionMode"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfRemoteEnabled"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfPowerFeeding"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfCurrCondTargetMarginDown"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfWorstCaseTargetMarginDown"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfCurrCondTargetMarginUp"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfWorstCaseTargetMarginUp"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfUsedTargetMargins"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfReferenceClock"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfLineProbeEnable"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfProfileRowStatus"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslSpanConfProfileGroup.setDescription("This group supports objects that constitute configuration profiles for configuring span-related parameters in SHDSL lines.")

hdsl2ShdslWirePairGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 14)
)
hdsl2ShdslWirePairGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrTipRingReversal"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrActivationState"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslWirePairGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslWirePairGroup.setDescription("This group supports objects that provide the status of SHDSL-specific wire pairs.")

hdsl2ShdslPayloadRateGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 15)
)
hdsl2ShdslPayloadRateGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslStatusMaxAttainablePayloadRate"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslStatusActualPayloadRate"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslPayloadRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    hdsl2ShdslPayloadRateGroup.setDescription("This group supports objects for retrieving payload rates that exclude any framing overhead.")


# Notification objects

hdsl2ShdslLoopAttenCrossing = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 1)
)
hdsl2ShdslLoopAttenCrossing.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrAtn"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshLoopAttenuation"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslLoopAttenCrossing.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslLoopAttenCrossing.setDescription("This notification indicates that the loop attenuation threshold (as per the hdsl2ShdslEndpointThreshLoopAttenuation value) has been reached/exceeded for the HDSL2/SHDSL segment endpoint.")

hdsl2ShdslSNRMarginCrossing = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 2)
)
hdsl2ShdslSNRMarginCrossing.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrSnrMgn"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshSNRMargin"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslSNRMarginCrossing.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslSNRMarginCrossing.setDescription("This notification indicates that the SNR margin threshold (as per the hdsl2ShdslEndpointThreshSNRMargin value) has been reached/exceeded for the HDSL2/SHDSL segment endpoint.")

hdsl2ShdslPerfESThresh = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 3)
)
hdsl2ShdslPerfESThresh.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshES"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslPerfESThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslPerfESThresh.setDescription("This notification indicates that the errored seconds threshold (as per the hdsl2ShdslEndpointThreshES value) has been reached/exceeded for the HDSL2/SHDSL segment endpoint.")

hdsl2ShdslPerfSESThresh = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 4)
)
hdsl2ShdslPerfSESThresh.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinSES"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshSES"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslPerfSESThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslPerfSESThresh.setDescription("This notification indicates that the severely errored seconds threshold (as per the hdsl2ShdslEndpointThreshSES value) has been reached/exceeded for the HDSL2/SHDSL segment endpoint.")

hdsl2ShdslPerfCRCanomaliesThresh = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 5)
)
hdsl2ShdslPerfCRCanomaliesThresh.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinCRCanomalies"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshCRCanomalies"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslPerfCRCanomaliesThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslPerfCRCanomaliesThresh.setDescription("This notification indicates that the CRC anomalies threshold (as per the hdsl2ShdslEndpointThreshCRCanomalies value) has been reached/exceeded for the HDSL2/SHDSL segment endpoint.")

hdsl2ShdslPerfLOSWSThresh = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 6)
)
hdsl2ShdslPerfLOSWSThresh.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinLOSWS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshLOSWS"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslPerfLOSWSThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslPerfLOSWSThresh.setDescription("This notification indicates that the LOSW Seconds threshold (as per the hdsl2ShdslEndpointThreshLOSWS value) has been reached/exceeded for the HDSL2/SHDSL segment endpoint.")

hdsl2ShdslPerfUASThresh = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 7)
)
hdsl2ShdslPerfUASThresh.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurr15MinUAS"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointThreshUAS"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslPerfUASThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslPerfUASThresh.setDescription("This notification indicates that the unavailable seconds threshold (as per the hdsl2ShdslEndpointThreshUAS value) has been reached/exceeded for the HDSL2/SHDSL segment endpoint.")

hdsl2ShdslSpanInvalidNumRepeaters = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 8)
)
hdsl2ShdslSpanInvalidNumRepeaters.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfNumRepeaters")
)
if mibBuilder.loadTexts:
    hdsl2ShdslSpanInvalidNumRepeaters.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslSpanInvalidNumRepeaters.setDescription("This notification indicates that a mismatch has been detected between the number of repeater/regenerator units configured for an HDSL2/SHDSL line via the hdsl2ShdslSpanConfNumRepeaters object and the actual number of repeater/regenerator units discovered via the EOC.")

hdsl2ShdslLoopbackFailure = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 9)
)
hdsl2ShdslLoopbackFailure.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintLoopbackConfig")
)
if mibBuilder.loadTexts:
    hdsl2ShdslLoopbackFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslLoopbackFailure.setDescription("This notification indicates that an endpoint maintenance loopback command failed for an HDSL2/SHDSL segment.")

hdsl2ShdslpowerBackoff = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 10)
)
hdsl2ShdslpowerBackoff.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrStatus")
)
if mibBuilder.loadTexts:
    hdsl2ShdslpowerBackoff.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslpowerBackoff.setDescription("This notification indicates that the bit setting for powerBackoff in the hdsl2ShdslEndpointCurrStatus object for this endpoint has changed.")

hdsl2ShdsldeviceFault = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 11)
)
hdsl2ShdsldeviceFault.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrStatus")
)
if mibBuilder.loadTexts:
    hdsl2ShdsldeviceFault.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdsldeviceFault.setDescription("This notification indicates that the bit setting for deviceFault in the hdsl2ShdslEndpointCurrStatus object for this endpoint has changed.")

hdsl2ShdsldcContinuityFault = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 12)
)
hdsl2ShdsldcContinuityFault.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrStatus")
)
if mibBuilder.loadTexts:
    hdsl2ShdsldcContinuityFault.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdsldcContinuityFault.setDescription("This notification indicates that the bit setting for dcContinuityFault in the hdsl2ShdslEndpointCurrStatus object for this endpoint has changed.")

hdsl2ShdslconfigInitFailure = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 13)
)
hdsl2ShdslconfigInitFailure.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrStatus")
)
if mibBuilder.loadTexts:
    hdsl2ShdslconfigInitFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslconfigInitFailure.setDescription("This notification indicates that the bit setting for configInitFailure in the hdsl2ShdslEndpointCurrStatus object for this endpoint has changed.")

hdsl2ShdslprotocolInitFailure = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 14)
)
hdsl2ShdslprotocolInitFailure.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrStatus")
)
if mibBuilder.loadTexts:
    hdsl2ShdslprotocolInitFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslprotocolInitFailure.setDescription("This notification indicates that the bit setting for protocolInitFailure in the hdsl2ShdslEndpointCurrStatus object for this endpoint has changed.")

hdsl2ShdslnoNeighborPresent = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 15)
)
hdsl2ShdslnoNeighborPresent.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrStatus")
)
if mibBuilder.loadTexts:
    hdsl2ShdslnoNeighborPresent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslnoNeighborPresent.setDescription("This notification indicates that the bit setting for noNeighborPresent in the hdsl2ShdslEndpointCurrStatus object for this endpoint has changed.")

hdsl2ShdslLocalPowerLoss = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 48, 0, 16)
)
hdsl2ShdslLocalPowerLoss.setObjects(
    ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInvVendorID")
)
if mibBuilder.loadTexts:
    hdsl2ShdslLocalPowerLoss.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslLocalPowerLoss.setDescription("This notification indicates impending unit failure due to loss of local power (last gasp).")


# Notifications groups

hdsl2ShdslNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 1, 12)
)
hdsl2ShdslNotificationGroup.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslLoopAttenCrossing"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSNRMarginCrossing"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslPerfESThresh"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslPerfSESThresh"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslPerfCRCanomaliesThresh"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslPerfLOSWSThresh"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslPerfUASThresh"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanInvalidNumRepeaters"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslLoopbackFailure"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslpowerBackoff"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdsldeviceFault"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdsldcContinuityFault"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslconfigInitFailure"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslprotocolInitFailure"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslnoNeighborPresent"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslLocalPowerLoss"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslNotificationGroup.setDescription("This group supports notifications of significant conditions associated with HDSL2/SHDSL lines.")


# Agent capabilities


# Module compliance

hdsl2ShdslLineMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 2, 1)
)
hdsl2ShdslLineMibCompliance.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanStatusGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInventoryGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointConfGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl15MinIntervalGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintenanceGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointAlarmConfGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslNotificationGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInventoryShdslGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanShdslStatusGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfProfileGroup"))
)
if mibBuilder.loadTexts:
    hdsl2ShdslLineMibCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    hdsl2ShdslLineMibCompliance.setDescription("The compliance statement for SNMP entities that implement HDSL2 and SHDSL. The version of SHDSL supported in this compliance statement is g.shdsl. **** This compliance statement is deprecated. ****")

hdsl2GshdslbisLineMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 48, 3, 2, 2)
)
hdsl2GshdslbisLineMibCompliance.setObjects(
      *(("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanStatusGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInventoryGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointConfGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointCurrGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl15MinIntervalGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2Shdsl1DayIntervalGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslMaintenanceGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslEndpointAlarmConfGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslNotificationGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslInventoryShdslGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanShdslStatusGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslSpanConfProfileGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslWirePairGroup"),
        ("HDSL2-SHDSL-LINE-MIB", "hdsl2ShdslPayloadRateGroup"))
)
if mibBuilder.loadTexts:
    hdsl2GshdslbisLineMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    hdsl2GshdslbisLineMibCompliance.setDescription("The compliance statement for SNMP entities that implement HDSL2 and SHDSL. The version of SHDSL supported in this compliance statement is g.shdsl.bis.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "HDSL2-SHDSL-LINE-MIB",
    **{"Hdsl2ShdslPerfCurrDayCount": Hdsl2ShdslPerfCurrDayCount,
       "Hdsl2Shdsl1DayIntervalCount": Hdsl2Shdsl1DayIntervalCount,
       "Hdsl2ShdslPerfTimeElapsed": Hdsl2ShdslPerfTimeElapsed,
       "Hdsl2ShdslPerfIntervalThreshold": Hdsl2ShdslPerfIntervalThreshold,
       "Hdsl2ShdslUnitId": Hdsl2ShdslUnitId,
       "Hdsl2ShdslUnitSide": Hdsl2ShdslUnitSide,
       "Hdsl2ShdslWirePair": Hdsl2ShdslWirePair,
       "Hdsl2ShdslTransmissionModeType": Hdsl2ShdslTransmissionModeType,
       "Hdsl2ShdslClockReferenceType": Hdsl2ShdslClockReferenceType,
       "hdsl2ShdslMIB": hdsl2ShdslMIB,
       "hdsl2ShdslNotifications": hdsl2ShdslNotifications,
       "hdsl2ShdslLoopAttenCrossing": hdsl2ShdslLoopAttenCrossing,
       "hdsl2ShdslSNRMarginCrossing": hdsl2ShdslSNRMarginCrossing,
       "hdsl2ShdslPerfESThresh": hdsl2ShdslPerfESThresh,
       "hdsl2ShdslPerfSESThresh": hdsl2ShdslPerfSESThresh,
       "hdsl2ShdslPerfCRCanomaliesThresh": hdsl2ShdslPerfCRCanomaliesThresh,
       "hdsl2ShdslPerfLOSWSThresh": hdsl2ShdslPerfLOSWSThresh,
       "hdsl2ShdslPerfUASThresh": hdsl2ShdslPerfUASThresh,
       "hdsl2ShdslSpanInvalidNumRepeaters": hdsl2ShdslSpanInvalidNumRepeaters,
       "hdsl2ShdslLoopbackFailure": hdsl2ShdslLoopbackFailure,
       "hdsl2ShdslpowerBackoff": hdsl2ShdslpowerBackoff,
       "hdsl2ShdsldeviceFault": hdsl2ShdsldeviceFault,
       "hdsl2ShdsldcContinuityFault": hdsl2ShdsldcContinuityFault,
       "hdsl2ShdslconfigInitFailure": hdsl2ShdslconfigInitFailure,
       "hdsl2ShdslprotocolInitFailure": hdsl2ShdslprotocolInitFailure,
       "hdsl2ShdslnoNeighborPresent": hdsl2ShdslnoNeighborPresent,
       "hdsl2ShdslLocalPowerLoss": hdsl2ShdslLocalPowerLoss,
       "hdsl2ShdslMibObjects": hdsl2ShdslMibObjects,
       "hdsl2ShdslSpanConfTable": hdsl2ShdslSpanConfTable,
       "hdsl2ShdslSpanConfEntry": hdsl2ShdslSpanConfEntry,
       "hdsl2ShdslSpanConfNumRepeaters": hdsl2ShdslSpanConfNumRepeaters,
       "hdsl2ShdslSpanConfProfile": hdsl2ShdslSpanConfProfile,
       "hdsl2ShdslSpanConfAlarmProfile": hdsl2ShdslSpanConfAlarmProfile,
       "hdsl2ShdslSpanStatusTable": hdsl2ShdslSpanStatusTable,
       "hdsl2ShdslSpanStatusEntry": hdsl2ShdslSpanStatusEntry,
       "hdsl2ShdslStatusNumAvailRepeaters": hdsl2ShdslStatusNumAvailRepeaters,
       "hdsl2ShdslStatusMaxAttainableLineRate": hdsl2ShdslStatusMaxAttainableLineRate,
       "hdsl2ShdslStatusActualLineRate": hdsl2ShdslStatusActualLineRate,
       "hdsl2ShdslStatusTransmissionModeCurrent": hdsl2ShdslStatusTransmissionModeCurrent,
       "hdsl2ShdslStatusMaxAttainablePayloadRate": hdsl2ShdslStatusMaxAttainablePayloadRate,
       "hdsl2ShdslStatusActualPayloadRate": hdsl2ShdslStatusActualPayloadRate,
       "hdsl2ShdslInventoryTable": hdsl2ShdslInventoryTable,
       "hdsl2ShdslInventoryEntry": hdsl2ShdslInventoryEntry,
       "hdsl2ShdslInvIndex": hdsl2ShdslInvIndex,
       "hdsl2ShdslInvVendorID": hdsl2ShdslInvVendorID,
       "hdsl2ShdslInvVendorModelNumber": hdsl2ShdslInvVendorModelNumber,
       "hdsl2ShdslInvVendorSerialNumber": hdsl2ShdslInvVendorSerialNumber,
       "hdsl2ShdslInvVendorEOCSoftwareVersion": hdsl2ShdslInvVendorEOCSoftwareVersion,
       "hdsl2ShdslInvStandardVersion": hdsl2ShdslInvStandardVersion,
       "hdsl2ShdslInvVendorListNumber": hdsl2ShdslInvVendorListNumber,
       "hdsl2ShdslInvVendorIssueNumber": hdsl2ShdslInvVendorIssueNumber,
       "hdsl2ShdslInvVendorSoftwareVersion": hdsl2ShdslInvVendorSoftwareVersion,
       "hdsl2ShdslInvEquipmentCode": hdsl2ShdslInvEquipmentCode,
       "hdsl2ShdslInvVendorOther": hdsl2ShdslInvVendorOther,
       "hdsl2ShdslInvTransmissionModeCapability": hdsl2ShdslInvTransmissionModeCapability,
       "hdsl2ShdslEndpointConfTable": hdsl2ShdslEndpointConfTable,
       "hdsl2ShdslEndpointConfEntry": hdsl2ShdslEndpointConfEntry,
       "hdsl2ShdslEndpointSide": hdsl2ShdslEndpointSide,
       "hdsl2ShdslEndpointWirePair": hdsl2ShdslEndpointWirePair,
       "hdsl2ShdslEndpointAlarmConfProfile": hdsl2ShdslEndpointAlarmConfProfile,
       "hdsl2ShdslEndpointCurrTable": hdsl2ShdslEndpointCurrTable,
       "hdsl2ShdslEndpointCurrEntry": hdsl2ShdslEndpointCurrEntry,
       "hdsl2ShdslEndpointCurrAtn": hdsl2ShdslEndpointCurrAtn,
       "hdsl2ShdslEndpointCurrSnrMgn": hdsl2ShdslEndpointCurrSnrMgn,
       "hdsl2ShdslEndpointCurrStatus": hdsl2ShdslEndpointCurrStatus,
       "hdsl2ShdslEndpointES": hdsl2ShdslEndpointES,
       "hdsl2ShdslEndpointSES": hdsl2ShdslEndpointSES,
       "hdsl2ShdslEndpointCRCanomalies": hdsl2ShdslEndpointCRCanomalies,
       "hdsl2ShdslEndpointLOSWS": hdsl2ShdslEndpointLOSWS,
       "hdsl2ShdslEndpointUAS": hdsl2ShdslEndpointUAS,
       "hdsl2ShdslEndpointCurr15MinTimeElapsed": hdsl2ShdslEndpointCurr15MinTimeElapsed,
       "hdsl2ShdslEndpointCurr15MinES": hdsl2ShdslEndpointCurr15MinES,
       "hdsl2ShdslEndpointCurr15MinSES": hdsl2ShdslEndpointCurr15MinSES,
       "hdsl2ShdslEndpointCurr15MinCRCanomalies": hdsl2ShdslEndpointCurr15MinCRCanomalies,
       "hdsl2ShdslEndpointCurr15MinLOSWS": hdsl2ShdslEndpointCurr15MinLOSWS,
       "hdsl2ShdslEndpointCurr15MinUAS": hdsl2ShdslEndpointCurr15MinUAS,
       "hdsl2ShdslEndpointCurr1DayTimeElapsed": hdsl2ShdslEndpointCurr1DayTimeElapsed,
       "hdsl2ShdslEndpointCurr1DayES": hdsl2ShdslEndpointCurr1DayES,
       "hdsl2ShdslEndpointCurr1DaySES": hdsl2ShdslEndpointCurr1DaySES,
       "hdsl2ShdslEndpointCurr1DayCRCanomalies": hdsl2ShdslEndpointCurr1DayCRCanomalies,
       "hdsl2ShdslEndpointCurr1DayLOSWS": hdsl2ShdslEndpointCurr1DayLOSWS,
       "hdsl2ShdslEndpointCurr1DayUAS": hdsl2ShdslEndpointCurr1DayUAS,
       "hdsl2ShdslEndpointCurrTipRingReversal": hdsl2ShdslEndpointCurrTipRingReversal,
       "hdsl2ShdslEndpointCurrActivationState": hdsl2ShdslEndpointCurrActivationState,
       "hdsl2Shdsl15MinIntervalTable": hdsl2Shdsl15MinIntervalTable,
       "hdsl2Shdsl15MinIntervalEntry": hdsl2Shdsl15MinIntervalEntry,
       "hdsl2Shdsl15MinIntervalNumber": hdsl2Shdsl15MinIntervalNumber,
       "hdsl2Shdsl15MinIntervalES": hdsl2Shdsl15MinIntervalES,
       "hdsl2Shdsl15MinIntervalSES": hdsl2Shdsl15MinIntervalSES,
       "hdsl2Shdsl15MinIntervalCRCanomalies": hdsl2Shdsl15MinIntervalCRCanomalies,
       "hdsl2Shdsl15MinIntervalLOSWS": hdsl2Shdsl15MinIntervalLOSWS,
       "hdsl2Shdsl15MinIntervalUAS": hdsl2Shdsl15MinIntervalUAS,
       "hdsl2Shdsl1DayIntervalTable": hdsl2Shdsl1DayIntervalTable,
       "hdsl2Shdsl1DayIntervalEntry": hdsl2Shdsl1DayIntervalEntry,
       "hdsl2Shdsl1DayIntervalNumber": hdsl2Shdsl1DayIntervalNumber,
       "hdsl2Shdsl1DayIntervalMoniSecs": hdsl2Shdsl1DayIntervalMoniSecs,
       "hdsl2Shdsl1DayIntervalES": hdsl2Shdsl1DayIntervalES,
       "hdsl2Shdsl1DayIntervalSES": hdsl2Shdsl1DayIntervalSES,
       "hdsl2Shdsl1DayIntervalCRCanomalies": hdsl2Shdsl1DayIntervalCRCanomalies,
       "hdsl2Shdsl1DayIntervalLOSWS": hdsl2Shdsl1DayIntervalLOSWS,
       "hdsl2Shdsl1DayIntervalUAS": hdsl2Shdsl1DayIntervalUAS,
       "hdsl2ShdslEndpointMaintTable": hdsl2ShdslEndpointMaintTable,
       "hdsl2ShdslEndpointMaintEntry": hdsl2ShdslEndpointMaintEntry,
       "hdsl2ShdslMaintLoopbackConfig": hdsl2ShdslMaintLoopbackConfig,
       "hdsl2ShdslMaintTipRingReversal": hdsl2ShdslMaintTipRingReversal,
       "hdsl2ShdslMaintPowerBackOff": hdsl2ShdslMaintPowerBackOff,
       "hdsl2ShdslMaintSoftRestart": hdsl2ShdslMaintSoftRestart,
       "hdsl2ShdslUnitMaintTable": hdsl2ShdslUnitMaintTable,
       "hdsl2ShdslUnitMaintEntry": hdsl2ShdslUnitMaintEntry,
       "hdsl2ShdslMaintLoopbackTimeout": hdsl2ShdslMaintLoopbackTimeout,
       "hdsl2ShdslMaintUnitPowerSource": hdsl2ShdslMaintUnitPowerSource,
       "hdsl2ShdslSpanConfProfileTable": hdsl2ShdslSpanConfProfileTable,
       "hdsl2ShdslSpanConfProfileEntry": hdsl2ShdslSpanConfProfileEntry,
       "hdsl2ShdslSpanConfProfileName": hdsl2ShdslSpanConfProfileName,
       "hdsl2ShdslSpanConfWireInterface": hdsl2ShdslSpanConfWireInterface,
       "hdsl2ShdslSpanConfMinLineRate": hdsl2ShdslSpanConfMinLineRate,
       "hdsl2ShdslSpanConfMaxLineRate": hdsl2ShdslSpanConfMaxLineRate,
       "hdsl2ShdslSpanConfPSD": hdsl2ShdslSpanConfPSD,
       "hdsl2ShdslSpanConfTransmissionMode": hdsl2ShdslSpanConfTransmissionMode,
       "hdsl2ShdslSpanConfRemoteEnabled": hdsl2ShdslSpanConfRemoteEnabled,
       "hdsl2ShdslSpanConfPowerFeeding": hdsl2ShdslSpanConfPowerFeeding,
       "hdsl2ShdslSpanConfCurrCondTargetMarginDown": hdsl2ShdslSpanConfCurrCondTargetMarginDown,
       "hdsl2ShdslSpanConfWorstCaseTargetMarginDown": hdsl2ShdslSpanConfWorstCaseTargetMarginDown,
       "hdsl2ShdslSpanConfCurrCondTargetMarginUp": hdsl2ShdslSpanConfCurrCondTargetMarginUp,
       "hdsl2ShdslSpanConfWorstCaseTargetMarginUp": hdsl2ShdslSpanConfWorstCaseTargetMarginUp,
       "hdsl2ShdslSpanConfUsedTargetMargins": hdsl2ShdslSpanConfUsedTargetMargins,
       "hdsl2ShdslSpanConfReferenceClock": hdsl2ShdslSpanConfReferenceClock,
       "hdsl2ShdslSpanConfLineProbeEnable": hdsl2ShdslSpanConfLineProbeEnable,
       "hdsl2ShdslSpanConfProfileRowStatus": hdsl2ShdslSpanConfProfileRowStatus,
       "hdsl2ShdslEndpointAlarmConfProfileTable": hdsl2ShdslEndpointAlarmConfProfileTable,
       "hdsl2ShdslEndpointAlarmConfProfileEntry": hdsl2ShdslEndpointAlarmConfProfileEntry,
       "hdsl2ShdslEndpointAlarmConfProfileName": hdsl2ShdslEndpointAlarmConfProfileName,
       "hdsl2ShdslEndpointThreshLoopAttenuation": hdsl2ShdslEndpointThreshLoopAttenuation,
       "hdsl2ShdslEndpointThreshSNRMargin": hdsl2ShdslEndpointThreshSNRMargin,
       "hdsl2ShdslEndpointThreshES": hdsl2ShdslEndpointThreshES,
       "hdsl2ShdslEndpointThreshSES": hdsl2ShdslEndpointThreshSES,
       "hdsl2ShdslEndpointThreshCRCanomalies": hdsl2ShdslEndpointThreshCRCanomalies,
       "hdsl2ShdslEndpointThreshLOSWS": hdsl2ShdslEndpointThreshLOSWS,
       "hdsl2ShdslEndpointThreshUAS": hdsl2ShdslEndpointThreshUAS,
       "hdsl2ShdslEndpointAlarmConfProfileRowStatus": hdsl2ShdslEndpointAlarmConfProfileRowStatus,
       "hdsl2ShdslConformance": hdsl2ShdslConformance,
       "hdsl2ShdslGroups": hdsl2ShdslGroups,
       "hdsl2ShdslSpanConfGroup": hdsl2ShdslSpanConfGroup,
       "hdsl2ShdslSpanStatusGroup": hdsl2ShdslSpanStatusGroup,
       "hdsl2ShdslInventoryShdslGroup": hdsl2ShdslInventoryShdslGroup,
       "hdsl2ShdslSpanShdslStatusGroup": hdsl2ShdslSpanShdslStatusGroup,
       "hdsl2ShdslInventoryGroup": hdsl2ShdslInventoryGroup,
       "hdsl2ShdslEndpointConfGroup": hdsl2ShdslEndpointConfGroup,
       "hdsl2ShdslEndpointCurrGroup": hdsl2ShdslEndpointCurrGroup,
       "hdsl2Shdsl15MinIntervalGroup": hdsl2Shdsl15MinIntervalGroup,
       "hdsl2Shdsl1DayIntervalGroup": hdsl2Shdsl1DayIntervalGroup,
       "hdsl2ShdslMaintenanceGroup": hdsl2ShdslMaintenanceGroup,
       "hdsl2ShdslEndpointAlarmConfGroup": hdsl2ShdslEndpointAlarmConfGroup,
       "hdsl2ShdslNotificationGroup": hdsl2ShdslNotificationGroup,
       "hdsl2ShdslSpanConfProfileGroup": hdsl2ShdslSpanConfProfileGroup,
       "hdsl2ShdslWirePairGroup": hdsl2ShdslWirePairGroup,
       "hdsl2ShdslPayloadRateGroup": hdsl2ShdslPayloadRateGroup,
       "hdsl2ShdslCompliances": hdsl2ShdslCompliances,
       "hdsl2ShdslLineMibCompliance": hdsl2ShdslLineMibCompliance,
       "hdsl2GshdslbisLineMibCompliance": hdsl2GshdslbisLineMibCompliance}
)
