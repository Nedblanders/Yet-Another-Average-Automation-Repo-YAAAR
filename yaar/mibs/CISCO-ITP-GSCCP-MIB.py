# SNMP MIB module (CISCO-ITP-GSCCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-GSCCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:39:21 2026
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

(cgspCLLICode,
 cgspEventSequenceNumber,
 cgspInstNetwork) = mibBuilder.importSymbols(
    "CISCO-ITP-GSP-MIB",
    "cgspCLLICode",
    "cgspEventSequenceNumber",
    "cgspInstNetwork")

(CItpTcDisplayPC,
 CItpTcGtaLongAddr,
 CItpTcGtaLongDisplay,
 CItpTcGtaLongDisplayLen,
 CItpTcNAI,
 CItpTcNetworkName,
 CItpTcNumberingPlan,
 CItpTcPointCode,
 CItpTcSubSystemNumber,
 CItpTcTableLoadStatus,
 CItpTcTranslationType,
 CItpTcURL,
 CItpTcXuaName) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcDisplayPC",
    "CItpTcGtaLongAddr",
    "CItpTcGtaLongDisplay",
    "CItpTcGtaLongDisplayLen",
    "CItpTcNAI",
    "CItpTcNetworkName",
    "CItpTcNumberingPlan",
    "CItpTcPointCode",
    "CItpTcSubSystemNumber",
    "CItpTcTableLoadStatus",
    "CItpTcTranslationType",
    "CItpTcURL",
    "CItpTcXuaName")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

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

ciscoGsccpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335)
)
if mibBuilder.loadTexts:
    ciscoGsccpMIB.setRevisions(
        ("2009-11-08 00:00",
         "2009-05-25 00:00",
         "2008-11-24 00:00",
         "2005-11-10 00:00",
         "2004-12-22 00:00",
         "2004-11-16 00:00",
         "2004-04-30 00:00",
         "2003-09-30 00:00",
         "2003-08-21 00:00",
         "2003-03-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIB.setLastUpdated("201003050000Z")
if mibBuilder.loadTexts:
    ciscoGsccpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGsccpMIB.setContactInfo("Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoGsccpMIB.setDescription("The MIB for signalling Connection Control Part(SCCP) messages transported over Signalling System No. 7 (SS7) Network via Cisco IP Transfer Point. This MIB provides information specified in ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 Signalling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT Signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signalling System No. 7. The IETF Working Group Signalling Transport (SIGTRAN) has defined MTP3 User Adaptation (M3UA) and SCCP User Adaptation (SUA) protocols. The drafts can be found at: http://www.ietf.org/html.charters/sigtran-charter.html This MIB consists of the following tables: Instance Table Concerned Point Code List Table Mated Application (MAP) Table Global Title Translation (GTT) Selector Table Global Title Address (GTA) Table Application Group Table Prefix Conversion Table Translation Entries Table Global Title Errors Table Abbreviations: CDPA - Called Party Address CGPA - Calling Party Address CLLI - Common Language Location Codes CR - Connection Request message CREF - Connection Refusal message DPC - Destination Point Code ERR - Error message GTA - Global Title Address GTI - Global Title Indicator GTT - Global Title Translation LUDT - long unitdata message LUDTS - long unitdata service message M2PA - MTP2 Peer-to-Peer Adaptation Layer M3UA - MTP3-User Adaptation MAP - Mated Application Table MSU - Message Signal Unit MTP - Message Transport Protocol MTP2 - Layer 2 of Message Transport Protocol MTP3 - Layer 3 of Message Transport Protocol NAI - Nature of Address Indicator NP - Numbering Plan OPC - Originating Point Code PC - Point Code RTN - Route Table Name RSR - Reset Request message SCCP - Signalling Connection Control Part SCTP - Stream Transmission Protocol(RFC 2960) SI - Signalling Indicator SP - Signalling Point SLC - Signalling Link Code SLS - Signalling Link Selector SSN - Subsystem Number SUA - SCCP-User Adaptation TFR - Transfer Restricted messages TT - Title Translation UDT - unitdata message UDTS - unitdata service message XUDT - extended unitdata message XUDTS - extended unitdata service message")


# Types definitions


# TEXTUAL-CONVENTIONS



class CgsccpConPcListName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 12),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with SCCP GTT Concerned Point Code list name."


class CgsccpGttSelName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 12),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with SCCP GTT Selector."


class CgsccpGttAppName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 12),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with SCCP GTT Application Group."


class CgsccpGttPrefName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 12),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with SCCP GTT Prefix Conversion table. This name is supported as octet string containing administrative information in human-readable form. The use of control codes should be avoided. The use of newline should be avoided. The use of leading or trailing white space should be avoided."


class CgsccpGttDisplaySS(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 3),
    )

    if mibBuilder.loadTexts:
        description = "The subsystem number in display format."


class CgsccpGttAppCost(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )

    if mibBuilder.loadTexts:
        description = "The cost associated with an entry in SCCP GTT Application Group."


class CgsccpGttAppType(TextualConvention, Integer32):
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
        *(("pc", 1),
          ("pcssn", 2),
          ("as", 3))
    )

    if mibBuilder.loadTexts:
        description = "The list of application types in Application Group 'pc' : The application type is a point code. 'pcssn' : The application type is a point code and subsystem number (SSN). 'as' : The application type is an M3UA or SUA Application Server (AS)."


class CgsccpGttMapType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("primary", 1),
          ("backup", 2))
    )

    if mibBuilder.loadTexts:
        description = "The list of SCCP GTT Mated Application type 'primary' : The mated application is primary 'backup' : The mated application is backup."


class CgsccpGttGtaResType(TextualConvention, Integer32):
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
        *(("pc", 1),
          ("pcssn", 2),
          ("app", 3),
          ("as", 4))
    )

    if mibBuilder.loadTexts:
        description = "The list of SCCP GTT Result Type 'pc' : The GTA translates to a point code. 'pcssn' : The GTA translates to a point code and optional SSN 'app' : The GTA translates to a GTT Application Group. 'as' : The GTA translates to an M3UA or SUA Application Server (AS) name."


class CgsccpGttRoutingInd(TextualConvention, Integer32):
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("ri2gt", 1),
          ("ri2ssn", 2),
          ("ssnRI2gt", 3),
          ("ssnRI2ssn", 4),
          ("replTT", 5),
          ("riNotAppl", 6),
          ("riUndef", 7))
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Routing Indicator 'ri2gt' : Set RI to GT 'ri2ssn' : Set RI to SSN 'ssnRI2ssn' : Replace SSN and set RI to GT 'ssnRI2gt' : Replace SSN and set RI to SSN 'replTT' : Replace the TT 'riNotAppl' : RI is not applicable 'riUndef' : RI is undefined."


class CgsccpGttMapPcStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("allowed", 1),
          ("prohibited", 2))
    )

    if mibBuilder.loadTexts:
        description = "The list of SCCP GTT Mated App point code status 'allowed' : The mated application is allowed 'prohibited' : The mated application is prohibited."


class CgsccpGttMapSsStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("allowed", 1),
          ("prohibited", 2))
    )

    if mibBuilder.loadTexts:
        description = "The list of SCCP GTT Mated App subsystem status 'allowed' : The mated application is allowed 'prohibited' : The mated application is prohibited."


class CgsccpGttMultInd(TextualConvention, Integer32):
    status = "current"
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
        *(("solitary", 1),
          ("shared", 2),
          ("dominant", 3),
          ("cost", 4),
          ("cgpa", 5),
          ("wrr", 6))
    )

    if mibBuilder.loadTexts:
        description = "The list of SCCP GTT Multiplicity Indicator 'solitary' : The application is solitary 'shared' : The application is shared 'dominant' : The application is dominant 'cost' : The application uses cost 'cgpa' : The application is shared and uses calling party address and weighting factor. 'wrr' : The application is shared and uses weighting factor"


class CgsccpGttMapCongStatus(TextualConvention, Integer32):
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
        *(("notCong", 1),
          ("congLevel1", 2),
          ("congLevel2", 3),
          ("congLevel3", 4))
    )

    if mibBuilder.loadTexts:
        description = "The list of SCCP GTT Mated App congestion status 'NotCong' : The point code not congested 'CongLevel1' : The congestion level 1 'CongLevel2' : The congestion level 2 'CongLevel3' : The congestion level 3."


class CgsccpGttTransType(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Translation Type (TT)."


class CgsccpGttQOS(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Quality of Service (QOS). The '255' value indicates that QOS is not configured."


class CgsccpGttGlobalTitleInd(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Global Title Indicator (GTI). The following values are generally used: No global title included (0), For ITU, GT includes NAI only (1), For ANSI, GT includes TT, NP and encoding scheme (1), GT includes only TT (2), GT includes TT, NP and encoding scheme (3), GT includes TT, NP, encoding scheme, NAI (4), Maximum GTI (15), Invalid GTI (253), Wild GTI (254)."
    if mibBuilder.loadTexts:
        reference = "The Global Title Indicator is defined in the International Telecommunication Union standard Q.713: Specifications of Signalling System No. 7 - Signalling Connection Control Part (SCCP) section 3.4.1 Address Indicator."


class CgsccpClass(TextualConvention, Integer32):
    status = "current"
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
        *(("class0", 1),
          ("class1", 2),
          ("class2", 3),
          ("class3", 4),
          ("class4", 5))
    )

    if mibBuilder.loadTexts:
        description = "The SCCP class of service involved 'class0' : class 0 of SCCP 'class1' : class 1 of SCCP 'class2' : class 2 of SCCP 'class3' : class 3 of SCCP 'class4' : class 4 of SCCP"


# MIB Managed Objects in the order of their OIDs

_CiscoGsccpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoGsccpMIBNotifs = _CiscoGsccpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 0)
)
_CiscoGsccpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGsccpMIBObjects = _CiscoGsccpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1)
)
_CgsccpScalars_ObjectIdentity = ObjectIdentity
cgsccpScalars = _CgsccpScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 1)
)


class _CgsccpGttTranslateSample_Type(Unsigned32):
    """Custom type cgsccpGttTranslateSample based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CgsccpGttTranslateSample_Type.__name__ = "Unsigned32"
_CgsccpGttTranslateSample_Object = MibScalar
cgsccpGttTranslateSample = _CgsccpGttTranslateSample_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 1, 1),
    _CgsccpGttTranslateSample_Type()
)
cgsccpGttTranslateSample.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsccpGttTranslateSample.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslateSample.setUnits("seconds")
if mibBuilder.loadTexts:
    cgsccpGttTranslateSample.setDescription("The length of the sample interval used to collect number of maximum Global Title Translations per second.")


class _CgsccpGttTranslatePeriod_Type(Unsigned32):
    """Custom type cgsccpGttTranslatePeriod based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3600),
    )


_CgsccpGttTranslatePeriod_Type.__name__ = "Unsigned32"
_CgsccpGttTranslatePeriod_Object = MibScalar
cgsccpGttTranslatePeriod = _CgsccpGttTranslatePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 1, 2),
    _CgsccpGttTranslatePeriod_Type()
)
cgsccpGttTranslatePeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsccpGttTranslatePeriod.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslatePeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cgsccpGttTranslatePeriod.setDescription("The length of the period used to collect the maximum Global Title Translations rate. Samples are calculated for the time period specified by the cgsccpGttTranslateSample object.")


class _CgsccpGttMapStateNotifEnabled_Type(TruthValue):
    """Custom type cgsccpGttMapStateNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgsccpGttMapStateNotifEnabled_Type.__name__ = "TruthValue"
_CgsccpGttMapStateNotifEnabled_Object = MibScalar
cgsccpGttMapStateNotifEnabled = _CgsccpGttMapStateNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 1, 3),
    _CgsccpGttMapStateNotifEnabled_Type()
)
cgsccpGttMapStateNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsccpGttMapStateNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapStateNotifEnabled.setDescription("The Map state notification truth value. 'true' Indicates that the ciscoGsccpGttMapStateChange notification is to be generated when the state changes. That is, the notification generation is enabled. 'false' Indicates that the ciscoGsccpGttMapStateChange notification generation is disabled.")


class _CgsccpGttLoadTableNotifEnabled_Type(TruthValue):
    """Custom type cgsccpGttLoadTableNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgsccpGttLoadTableNotifEnabled_Type.__name__ = "TruthValue"
_CgsccpGttLoadTableNotifEnabled_Object = MibScalar
cgsccpGttLoadTableNotifEnabled = _CgsccpGttLoadTableNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 1, 4),
    _CgsccpGttLoadTableNotifEnabled_Type()
)
cgsccpGttLoadTableNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsccpGttLoadTableNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttLoadTableNotifEnabled.setDescription("The GTT load table notification truth value. 'true' Indicates that the ciscoGsccpGttLoadTable notification is to be generated when the a configuration is loaded. That is, the notification generation is enabled. 'false' Indicates that the ciscoGsccpGttLoadTable notification generation is disabled.")


class _CgsccpGttTransErrorsNotifEnabled_Type(TruthValue):
    """Custom type cgsccpGttTransErrorsNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgsccpGttTransErrorsNotifEnabled_Type.__name__ = "TruthValue"
_CgsccpGttTransErrorsNotifEnabled_Object = MibScalar
cgsccpGttTransErrorsNotifEnabled = _CgsccpGttTransErrorsNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 1, 5),
    _CgsccpGttTransErrorsNotifEnabled_Type()
)
cgsccpGttTransErrorsNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsccpGttTransErrorsNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTransErrorsNotifEnabled.setDescription("The global title translation errors notification truth value as follows. 'true' Indicates that the ciscoGsccpGttErrors notification is to be generated when the a configuration is loaded. That is, the notification generation is enabled. 'false' Indicates that the ciscoGsccpGttErrors notification generation is disabled.")


class _CgsccpGttErrorPeriod_Type(Unsigned32):
    """Custom type cgsccpGttErrorPeriod based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(30, 3600),
    )


_CgsccpGttErrorPeriod_Type.__name__ = "Unsigned32"
_CgsccpGttErrorPeriod_Object = MibScalar
cgsccpGttErrorPeriod = _CgsccpGttErrorPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 1, 6),
    _CgsccpGttErrorPeriod_Type()
)
cgsccpGttErrorPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsccpGttErrorPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cgsccpGttErrorPeriod.setDescription("The length of the sample window used to collect global title translations errors.")


class _CgsccpGttErrorRecoveryCount_Type(Unsigned32):
    """Custom type cgsccpGttErrorRecoveryCount based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CgsccpGttErrorRecoveryCount_Type.__name__ = "Unsigned32"
_CgsccpGttErrorRecoveryCount_Object = MibScalar
cgsccpGttErrorRecoveryCount = _CgsccpGttErrorRecoveryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 1, 7),
    _CgsccpGttErrorRecoveryCount_Type()
)
cgsccpGttErrorRecoveryCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsccpGttErrorRecoveryCount.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorRecoveryCount.setUnits("windows")
if mibBuilder.loadTexts:
    cgsccpGttErrorRecoveryCount.setDescription("The number contiguous sample windows that have to be error free before the ciscoGsccpGttErrors notifications will be generated indicating end of global title translation errors condition.")
_CgsccpInst_ObjectIdentity = ObjectIdentity
cgsccpInst = _CgsccpInst_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2)
)
_CgsccpInstTable_Object = MibTable
cgsccpInstTable = _CgsccpInstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cgsccpInstTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstTable.setDescription("SCCP information per instance of signalling point.")
_CgsccpInstTableEntry_Object = MibTableRow
cgsccpInstTableEntry = _CgsccpInstTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1)
)
cgsccpInstTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cgsccpInstTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstTableEntry.setDescription("Global Title information per instance of signalling point.")
_CgsccpInstTotalMsgs_Type = Counter32
_CgsccpInstTotalMsgs_Object = MibTableColumn
cgsccpInstTotalMsgs = _CgsccpInstTotalMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 1),
    _CgsccpInstTotalMsgs_Type()
)
cgsccpInstTotalMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstTotalMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstTotalMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstTotalMsgs.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9. ANSI GR-82-CORE 6.4.3 Translation Type Measurements item 1.")
if mibBuilder.loadTexts:
    cgsccpInstTotalMsgs.setDescription("This counter is incremented every time a message is handled from a local or remote subsystem(Q752/9.3).")
_CgsccpInstLocalMsgs_Type = Counter32
_CgsccpInstLocalMsgs_Object = MibTableColumn
cgsccpInstLocalMsgs = _CgsccpInstLocalMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 2),
    _CgsccpInstLocalMsgs_Type()
)
cgsccpInstLocalMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstLocalMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstLocalMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstLocalMsgs.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstLocalMsgs.setDescription("This counter is incremented every time a message is handled from a local subsystem(Q752/9.4).")
_CgsccpInstTotalGttMsgs_Type = Counter32
_CgsccpInstTotalGttMsgs_Object = MibTableColumn
cgsccpInstTotalGttMsgs = _CgsccpInstTotalGttMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 3),
    _CgsccpInstTotalGttMsgs_Type()
)
cgsccpInstTotalGttMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstTotalGttMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstTotalGttMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstTotalGttMsgs.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9. ANSI GR-82-CORE 6.4.2 System Total Measurements Item 7.")
if mibBuilder.loadTexts:
    cgsccpInstTotalGttMsgs.setDescription("This counter is incremented every time a message requiring global title translation (Q752/9.5) is handled.")
_CgsccpInstUDTMsgsSent_Type = Counter32
_CgsccpInstUDTMsgsSent_Object = MibTableColumn
cgsccpInstUDTMsgsSent = _CgsccpInstUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 4),
    _CgsccpInstUDTMsgsSent_Type()
)
cgsccpInstUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstUDTMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstUDTMsgsSent.setDescription("This counter is incremented every time a unitdata (UDT) message is sent (Q752/9 bis.1).")
_CgsccpInstUDTSMsgsSent_Type = Counter32
_CgsccpInstUDTSMsgsSent_Object = MibTableColumn
cgsccpInstUDTSMsgsSent = _CgsccpInstUDTSMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 5),
    _CgsccpInstUDTSMsgsSent_Type()
)
cgsccpInstUDTSMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsSent.setDescription("This counter is incremented every time a unitdata service (UDTS) message is sent (Q752/9 bis.2).")
_CgsccpInstUDTSMsgsAttempted_Type = Counter32
_CgsccpInstUDTSMsgsAttempted_Object = MibTableColumn
cgsccpInstUDTSMsgsAttempted = _CgsccpInstUDTSMsgsAttempted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 6),
    _CgsccpInstUDTSMsgsAttempted_Type()
)
cgsccpInstUDTSMsgsAttempted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsAttempted.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsAttempted.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsAttempted.setDescription("This counter is incremented every time a unitdata service (UDTS) message attempted, but may or may not be sent. The actual number of unitdata service (UDTS) message sent is reflected in the cgsccpInstUDTSMsgsSent object.")
_CgsccpInstUDTMsgsRcvd_Type = Counter32
_CgsccpInstUDTMsgsRcvd_Object = MibTableColumn
cgsccpInstUDTMsgsRcvd = _CgsccpInstUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 7),
    _CgsccpInstUDTMsgsRcvd_Type()
)
cgsccpInstUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstUDTMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstUDTMsgsRcvd.setDescription("This counter is incremented every time a unitdata (UDT) message is received (Q752/9 bis.3).")
_CgsccpInstUDTSMsgsRcvd_Type = Counter32
_CgsccpInstUDTSMsgsRcvd_Object = MibTableColumn
cgsccpInstUDTSMsgsRcvd = _CgsccpInstUDTSMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 8),
    _CgsccpInstUDTSMsgsRcvd_Type()
)
cgsccpInstUDTSMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstUDTSMsgsRcvd.setDescription("This counter is incremented every time a unitdata service (UDTS) message is received (Q752/9 bis.4).")
_CgsccpInstXUDTMsgsSent_Type = Counter32
_CgsccpInstXUDTMsgsSent_Object = MibTableColumn
cgsccpInstXUDTMsgsSent = _CgsccpInstXUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 9),
    _CgsccpInstXUDTMsgsSent_Type()
)
cgsccpInstXUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstXUDTMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstXUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstXUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstXUDTMsgsSent.setDescription("This counter is incremented every time an extended unitdata (XUDT) message is sent (Q752/9 bis.13).")
_CgsccpInstXUDTSMsgsAttempted_Type = Counter32
_CgsccpInstXUDTSMsgsAttempted_Object = MibTableColumn
cgsccpInstXUDTSMsgsAttempted = _CgsccpInstXUDTSMsgsAttempted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 10),
    _CgsccpInstXUDTSMsgsAttempted_Type()
)
cgsccpInstXUDTSMsgsAttempted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsAttempted.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsAttempted.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsAttempted.setDescription("This counter is incremented every time an extended unitdata service (XUDTS) message attempted, but may or may not be sent. The actual number of extended unitdata service (UDTS) message sent is reflected in the cgsccpInstXUDTMsgsSent object.")
_CgsccpInstXUDTSMsgsSent_Type = Counter32
_CgsccpInstXUDTSMsgsSent_Object = MibTableColumn
cgsccpInstXUDTSMsgsSent = _CgsccpInstXUDTSMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 11),
    _CgsccpInstXUDTSMsgsSent_Type()
)
cgsccpInstXUDTSMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsSent.setDescription("This counter is incremented every time an extended unitdata service (XUDTS) message is sent (Q752/9 bis.14).")
_CgsccpInstXUDTMsgsRcvd_Type = Counter32
_CgsccpInstXUDTMsgsRcvd_Object = MibTableColumn
cgsccpInstXUDTMsgsRcvd = _CgsccpInstXUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 12),
    _CgsccpInstXUDTMsgsRcvd_Type()
)
cgsccpInstXUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstXUDTMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstXUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstXUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstXUDTMsgsRcvd.setDescription("This counter is incremented every time a extended unitdata (XUDT) message is received (Q752/9 bis.15).")
_CgsccpInstXUDTSMsgsRcvd_Type = Counter32
_CgsccpInstXUDTSMsgsRcvd_Object = MibTableColumn
cgsccpInstXUDTSMsgsRcvd = _CgsccpInstXUDTSMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 13),
    _CgsccpInstXUDTSMsgsRcvd_Type()
)
cgsccpInstXUDTSMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstXUDTSMsgsRcvd.setDescription("This counter is incremented every time a extended unitdata service (XUDTS) message is received (Q752/9 bis.16).")
_CgsccpInstLUDTMsgsSent_Type = Counter32
_CgsccpInstLUDTMsgsSent_Object = MibTableColumn
cgsccpInstLUDTMsgsSent = _CgsccpInstLUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 14),
    _CgsccpInstLUDTMsgsSent_Type()
)
cgsccpInstLUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstLUDTMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstLUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstLUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstLUDTMsgsSent.setDescription("This counter is incremented every time a long unitdata (LUDT) message is sent (Q752/9 bis.17).")
_CgsccpInstLUDTSMsgsSent_Type = Counter32
_CgsccpInstLUDTSMsgsSent_Object = MibTableColumn
cgsccpInstLUDTSMsgsSent = _CgsccpInstLUDTSMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 15),
    _CgsccpInstLUDTSMsgsSent_Type()
)
cgsccpInstLUDTSMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstLUDTSMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstLUDTSMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstLUDTSMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstLUDTSMsgsSent.setDescription("This counter is incremented every time a long unitdata (LUDT) service message is sent (Q752/9 bis.18).")
_CgsccpInstLUDTMsgsRcvd_Type = Counter32
_CgsccpInstLUDTMsgsRcvd_Object = MibTableColumn
cgsccpInstLUDTMsgsRcvd = _CgsccpInstLUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 16),
    _CgsccpInstLUDTMsgsRcvd_Type()
)
cgsccpInstLUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstLUDTMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstLUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstLUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstLUDTMsgsRcvd.setDescription("This counter is incremented every time a long unitdata (LUDT) message is received (Q752/9 bis.19).")
_CgsccpInstLUDTSMsgsRcvd_Type = Counter32
_CgsccpInstLUDTSMsgsRcvd_Object = MibTableColumn
cgsccpInstLUDTSMsgsRcvd = _CgsccpInstLUDTSMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 17),
    _CgsccpInstLUDTSMsgsRcvd_Type()
)
cgsccpInstLUDTSMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstLUDTSMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstLUDTSMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstLUDTSMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstLUDTSMsgsRcvd.setDescription("This counter is incremented every time a long unitdata (LUDT) service message is received (Q752/9 bis.20).")
_CgsccpInstCrToMtp_Type = Counter32
_CgsccpInstCrToMtp_Object = MibTableColumn
cgsccpInstCrToMtp = _CgsccpInstCrToMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 18),
    _CgsccpInstCrToMtp_Type()
)
cgsccpInstCrToMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstCrToMtp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstCrToMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstCrToMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstCrToMtp.setDescription("This counter is incremented every time a Connection Request(CR) messages sent to MTP. This count include ISDN-UP with embedded CRs (Q752/9 bis.5).")
_CgsccpInstCrefToMtp_Type = Counter32
_CgsccpInstCrefToMtp_Object = MibTableColumn
cgsccpInstCrefToMtp = _CgsccpInstCrefToMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 19),
    _CgsccpInstCrefToMtp_Type()
)
cgsccpInstCrefToMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstCrefToMtp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstCrefToMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstCrefToMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstCrefToMtp.setDescription("This counter is incremented every time a Connection Refusal (CREF) message is sent to MTP (Q752/9 bis.6).")
_CgsccpInstCrFromMtp_Type = Counter32
_CgsccpInstCrFromMtp_Object = MibTableColumn
cgsccpInstCrFromMtp = _CgsccpInstCrFromMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 20),
    _CgsccpInstCrFromMtp_Type()
)
cgsccpInstCrFromMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstCrFromMtp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstCrFromMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstCrFromMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstCrFromMtp.setDescription("This counter is incremented every time a Connection Request messages received from MTP. This count includes ISDN- UP with embedded CRs (Q752/9 bis.7).")
_CgsccpInstCrefFromMtp_Type = Counter32
_CgsccpInstCrefFromMtp_Object = MibTableColumn
cgsccpInstCrefFromMtp = _CgsccpInstCrefFromMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 21),
    _CgsccpInstCrefFromMtp_Type()
)
cgsccpInstCrefFromMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstCrefFromMtp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstCrefFromMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstCrefFromMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstCrefFromMtp.setDescription("This counter is incremented every time a Connection Refusal (CREF) message is received from MTP (Q752/9 bis.8).")
_CgsccpInstRsrToMtp_Type = Counter32
_CgsccpInstRsrToMtp_Object = MibTableColumn
cgsccpInstRsrToMtp = _CgsccpInstRsrToMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 22),
    _CgsccpInstRsrToMtp_Type()
)
cgsccpInstRsrToMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstRsrToMtp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstRsrToMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstRsrToMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstRsrToMtp.setDescription("This counter is incremented every time a Reset Request (RSR) message is sent to MTP (Q752/9 bis.9).")
_CgsccpInstRsrFromMtp_Type = Counter32
_CgsccpInstRsrFromMtp_Object = MibTableColumn
cgsccpInstRsrFromMtp = _CgsccpInstRsrFromMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 23),
    _CgsccpInstRsrFromMtp_Type()
)
cgsccpInstRsrFromMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstRsrFromMtp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstRsrFromMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstRsrFromMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstRsrFromMtp.setDescription("This counter is incremented every time a Reset Request (RSR) message is received from MTP (Q752/9 bis.10).")
_CgsccpInstErrToMtp_Type = Counter32
_CgsccpInstErrToMtp_Object = MibTableColumn
cgsccpInstErrToMtp = _CgsccpInstErrToMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 24),
    _CgsccpInstErrToMtp_Type()
)
cgsccpInstErrToMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstErrToMtp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstErrToMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstErrToMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstErrToMtp.setDescription("This counter is incremented every time a Error Message (ERR) message is sent to MTP (Q752/9 bis.11).")
_CgsccpInstErrFromMtp_Type = Counter32
_CgsccpInstErrFromMtp_Object = MibTableColumn
cgsccpInstErrFromMtp = _CgsccpInstErrFromMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 25),
    _CgsccpInstErrFromMtp_Type()
)
cgsccpInstErrFromMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstErrFromMtp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstErrFromMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstErrFromMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpInstErrFromMtp.setDescription("This counter is incremented every time a Error Message (ERR) message is received from MTP (Q752/9 bis.12).")
_CgsccpInstQ752T7E1_Type = Counter32
_CgsccpInstQ752T7E1_Object = MibTableColumn
cgsccpInstQ752T7E1 = _CgsccpInstQ752T7E1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 26),
    _CgsccpInstQ752T7E1_Type()
)
cgsccpInstQ752T7E1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E1.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E1.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E1.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 1. ANSI GR-82-CORE 6.4.2 System Total Measurements Item 8.")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E1.setDescription("This counter is incremented every time a translation was requested for a combination of Translation Type, Numbering Plan and Nature of Address for which no translation exists in the signalling point. This occurs when no selector is available for the combination of parameters provided in the MSU.")
_CgsccpInstInvalidGttFormat_Type = Counter32
_CgsccpInstInvalidGttFormat_Object = MibTableColumn
cgsccpInstInvalidGttFormat = _CgsccpInstInvalidGttFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 27),
    _CgsccpInstInvalidGttFormat_Type()
)
cgsccpInstInvalidGttFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstInvalidGttFormat.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstInvalidGttFormat.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstInvalidGttFormat.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 8. ANSI GR-82-CORE 6.4.2 System Total Measurements Item 9.")
if mibBuilder.loadTexts:
    cgsccpInstInvalidGttFormat.setDescription("This counter is incremented every time an invalid Global Title format is found while performing the global title translation. This counter provides information related to the Q752 table 7 entry 8 measurement indicating syntax error detected in MSU")
_CgsccpInstQ752T7E13_Type = Counter32
_CgsccpInstQ752T7E13_Object = MibTableColumn
cgsccpInstQ752T7E13 = _CgsccpInstQ752T7E13_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 28),
    _CgsccpInstQ752T7E13_Type()
)
cgsccpInstQ752T7E13.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E13.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E13.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E13.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 13")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E13.setDescription("This counter is incremented every time a hop count violation is found in the MSU.")
_CgsccpInstMapNotFound_Type = Counter32
_CgsccpInstMapNotFound_Object = MibTableColumn
cgsccpInstMapNotFound = _CgsccpInstMapNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 29),
    _CgsccpInstMapNotFound_Type()
)
cgsccpInstMapNotFound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstMapNotFound.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstMapNotFound.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstMapNotFound.setDescription("This counter is incremented every time a global title translation is successful to a certain PC/SSN but it was not found in the GTT Mated Application table.")
_CgsccpInstQ752T7E7_Type = Counter32
_CgsccpInstQ752T7E7_Object = MibTableColumn
cgsccpInstQ752T7E7 = _CgsccpInstQ752T7E7_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 30),
    _CgsccpInstQ752T7E7_Type()
)
cgsccpInstQ752T7E7.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E7.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E7.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E7.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 13")
if mibBuilder.loadTexts:
    cgsccpInstQ752T7E7.setDescription("This counter is incremented every time a global title translation could not be performed due to an unequipped subsystem (SS).")
_CgsccpInstGttConfigStatus_Type = CItpTcTableLoadStatus
_CgsccpInstGttConfigStatus_Object = MibTableColumn
cgsccpInstGttConfigStatus = _CgsccpInstGttConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 31),
    _CgsccpInstGttConfigStatus_Type()
)
cgsccpInstGttConfigStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstGttConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstGttConfigStatus.setDescription("The status of the current load or status from the prior load operation.")
_CgsccpInstConfigTS_Type = TimeStamp
_CgsccpInstConfigTS_Object = MibTableColumn
cgsccpInstConfigTS = _CgsccpInstConfigTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 32),
    _CgsccpInstConfigTS_Type()
)
cgsccpInstConfigTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstConfigTS.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstConfigTS.setDescription("The value of sysUpTime at the time of the last creation or deletion or modification of an entry in the cgsccpGttConPcTable, cgsccpGttMapTable, cgsccpGttSelTable, cgsccpGttGtaTable, cgsccpGttAppGr2Table, or cgsccpGttPref2Table. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the these tables.")
_CgsccpInstGttConfigTS_Type = TimeStamp
_CgsccpInstGttConfigTS_Object = MibTableColumn
cgsccpInstGttConfigTS = _CgsccpInstGttConfigTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 33),
    _CgsccpInstGttConfigTS_Type()
)
cgsccpInstGttConfigTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstGttConfigTS.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstGttConfigTS.setDescription("The value of sysUpTime at the time of the last load of the GTT table using file format.")
_CgsccpInstLastURL_Type = CItpTcURL
_CgsccpInstLastURL_Object = MibTableColumn
cgsccpInstLastURL = _CgsccpInstLastURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 34),
    _CgsccpInstLastURL_Type()
)
cgsccpInstLastURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstLastURL.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstLastURL.setDescription("The URL used to load GTT tables.")
_CgsccpInstConPcTableEntries_Type = Gauge32
_CgsccpInstConPcTableEntries_Object = MibTableColumn
cgsccpInstConPcTableEntries = _CgsccpInstConPcTableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 35),
    _CgsccpInstConPcTableEntries_Type()
)
cgsccpInstConPcTableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstConPcTableEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstConPcTableEntries.setUnits("entries")
if mibBuilder.loadTexts:
    cgsccpInstConPcTableEntries.setDescription("The number of entries in the cgsccpGttConPcTable Table for this instance. Or in other words, the number concerned point-code entries for this signalling point.")
_CgsccpInstMapTableEntries_Type = Gauge32
_CgsccpInstMapTableEntries_Object = MibTableColumn
cgsccpInstMapTableEntries = _CgsccpInstMapTableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 36),
    _CgsccpInstMapTableEntries_Type()
)
cgsccpInstMapTableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstMapTableEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstMapTableEntries.setUnits("entries")
if mibBuilder.loadTexts:
    cgsccpInstMapTableEntries.setDescription("The number of entries in the cgsccpGttMapTable Table for this instance. Or in other words, the number of GTT Mated Application entries for this signalling point.")
_CgsccpInstGtaTableEntries_Type = Gauge32
_CgsccpInstGtaTableEntries_Object = MibTableColumn
cgsccpInstGtaTableEntries = _CgsccpInstGtaTableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 37),
    _CgsccpInstGtaTableEntries_Type()
)
cgsccpInstGtaTableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstGtaTableEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstGtaTableEntries.setUnits("entries")
if mibBuilder.loadTexts:
    cgsccpInstGtaTableEntries.setDescription("The number of entries in the cgsccpGttGtaTable Table for this instance. Or in other words, the number of GTT Global Title Address Table entries for this signalling point.")
_CgsccpInstSelTableEntries_Type = Gauge32
_CgsccpInstSelTableEntries_Object = MibTableColumn
cgsccpInstSelTableEntries = _CgsccpInstSelTableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 38),
    _CgsccpInstSelTableEntries_Type()
)
cgsccpInstSelTableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstSelTableEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstSelTableEntries.setUnits("entries")
if mibBuilder.loadTexts:
    cgsccpInstSelTableEntries.setDescription("The number of entries in the cgsccpGttSelTable Table for this instance. Or in other words, the number of GTT Selector Table entries for this signalling point.")
_CgsccpInstAppGrTableEntries_Type = Gauge32
_CgsccpInstAppGrTableEntries_Object = MibTableColumn
cgsccpInstAppGrTableEntries = _CgsccpInstAppGrTableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 39),
    _CgsccpInstAppGrTableEntries_Type()
)
cgsccpInstAppGrTableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstAppGrTableEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstAppGrTableEntries.setUnits("entries")
if mibBuilder.loadTexts:
    cgsccpInstAppGrTableEntries.setDescription("The number of entries in the cgsccpGttAppGrTable Table for this instance. Or in other words, the number of GTT Application Group Table entries for this signalling point.")
_CgsccpInstRowStatus_Type = RowStatus
_CgsccpInstRowStatus_Object = MibTableColumn
cgsccpInstRowStatus = _CgsccpInstRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 40),
    _CgsccpInstRowStatus_Type()
)
cgsccpInstRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpInstRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpInstTable following the RowStatus textual convention.")
_CgsccpInstPrefTableEntries_Type = Gauge32
_CgsccpInstPrefTableEntries_Object = MibTableColumn
cgsccpInstPrefTableEntries = _CgsccpInstPrefTableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 41),
    _CgsccpInstPrefTableEntries_Type()
)
cgsccpInstPrefTableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstPrefTableEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstPrefTableEntries.setUnits("entries")
if mibBuilder.loadTexts:
    cgsccpInstPrefTableEntries.setDescription("The number of entries in the cgsccpGttPref2Table Table for this instance. Or in other words, the number of GTT prefix conversion table entries for this signalling point.")
_CgsccpInstQ752Unqualified_Type = Counter32
_CgsccpInstQ752Unqualified_Object = MibTableColumn
cgsccpInstQ752Unqualified = _CgsccpInstQ752Unqualified_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 42),
    _CgsccpInstQ752Unqualified_Type()
)
cgsccpInstQ752Unqualified.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstQ752Unqualified.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstQ752Unqualified.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpInstQ752Unqualified.setDescription("This counter is incremented every time a global title translation is unsuccessful and the error type not covered by other specific error types.")


class _CgsccpInstErrorIndicator_Type(TruthValue):
    """Custom type cgsccpInstErrorIndicator based on TruthValue"""
    defaultValue = 2


_CgsccpInstErrorIndicator_Type.__name__ = "TruthValue"
_CgsccpInstErrorIndicator_Object = MibTableColumn
cgsccpInstErrorIndicator = _CgsccpInstErrorIndicator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 43),
    _CgsccpInstErrorIndicator_Type()
)
cgsccpInstErrorIndicator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstErrorIndicator.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstErrorIndicator.setDescription("This object indicates whether global title translation errors have occurred in last interval specified by the cgsccpGttErrorPeriod object.")
_CgsccpInstReassUnsup_Type = Counter32
_CgsccpInstReassUnsup_Object = MibTableColumn
cgsccpInstReassUnsup = _CgsccpInstReassUnsup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 44),
    _CgsccpInstReassUnsup_Type()
)
cgsccpInstReassUnsup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstReassUnsup.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstReassUnsup.setDescription("This counter is incremented every time a SCCP message is dropped due to an unsupported reassembly feature at this instance.")
_CgsccpInstReassFail_Type = Counter32
_CgsccpInstReassFail_Object = MibTableColumn
cgsccpInstReassFail = _CgsccpInstReassFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 45),
    _CgsccpInstReassFail_Type()
)
cgsccpInstReassFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstReassFail.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstReassFail.setDescription("This counter is incremented every time a SCCP message is dropped due to a reassembly failure at this instance.")
_CgsccpInstSegUnsup_Type = Counter32
_CgsccpInstSegUnsup_Object = MibTableColumn
cgsccpInstSegUnsup = _CgsccpInstSegUnsup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 46),
    _CgsccpInstSegUnsup_Type()
)
cgsccpInstSegUnsup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstSegUnsup.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstSegUnsup.setDescription("This counter is incremented every time a SCCP message is dropped due to an unsupported segmentation feature at this instance.")
_CgsccpInstSegFail_Type = Counter32
_CgsccpInstSegFail_Object = MibTableColumn
cgsccpInstSegFail = _CgsccpInstSegFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 2, 1, 1, 47),
    _CgsccpInstSegFail_Type()
)
cgsccpInstSegFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpInstSegFail.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpInstSegFail.setDescription("This counter is incremented every time a SCCP message is dropped due to a segmentation failure at this instance.")
_CgsccpGttConPc_ObjectIdentity = ObjectIdentity
cgsccpGttConPc = _CgsccpGttConPc_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 3)
)
_CgsccpGttConPcTable_Object = MibTable
cgsccpGttConPcTable = _CgsccpGttConPcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttConPcTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttConPcTable.setDescription("A table of concerned point codes.")
_CgsccpGttConPcTableEntry_Object = MibTableRow
cgsccpGttConPcTableEntry = _CgsccpGttConPcTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 3, 1, 1)
)
cgsccpGttConPcTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttConPcListName"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttConPointCode"),
)
if mibBuilder.loadTexts:
    cgsccpGttConPcTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttConPcTableEntry.setDescription("A list of concerned point codes.")
_CgsccpGttConPcListName_Type = CgsccpConPcListName
_CgsccpGttConPcListName_Object = MibTableColumn
cgsccpGttConPcListName = _CgsccpGttConPcListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 3, 1, 1, 1),
    _CgsccpGttConPcListName_Type()
)
cgsccpGttConPcListName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttConPcListName.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttConPcListName.setDescription("The name of the Concerned Point Code list.")
_CgsccpGttConPointCode_Type = CItpTcPointCode
_CgsccpGttConPointCode_Object = MibTableColumn
cgsccpGttConPointCode = _CgsccpGttConPointCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 3, 1, 1, 2),
    _CgsccpGttConPointCode_Type()
)
cgsccpGttConPointCode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttConPointCode.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttConPointCode.setDescription("The concerned point code for SCCP GTT.")
_CgsccpGttConPcRowStatus_Type = RowStatus
_CgsccpGttConPcRowStatus_Object = MibTableColumn
cgsccpGttConPcRowStatus = _CgsccpGttConPcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 3, 1, 1, 3),
    _CgsccpGttConPcRowStatus_Type()
)
cgsccpGttConPcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttConPcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttConPcRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpGttConPcTable following the RowStatus textual convention.")
_CgsccpGttMap_ObjectIdentity = ObjectIdentity
cgsccpGttMap = _CgsccpGttMap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4)
)
_CgsccpGttMapTable_Object = MibTable
cgsccpGttMapTable = _CgsccpGttMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapTable.setDescription("A table of SCCP GTT Mated Application (MAP) entries.")
_CgsccpGttMapTableEntry_Object = MibTableRow
cgsccpGttMapTableEntry = _CgsccpGttMapTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1)
)
cgsccpGttMapTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttMapPc"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttMapSsn"),
)
if mibBuilder.loadTexts:
    cgsccpGttMapTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapTableEntry.setDescription("A list of SCCP GTT MAP attributes.")
_CgsccpGttMapPc_Type = CItpTcPointCode
_CgsccpGttMapPc_Object = MibTableColumn
cgsccpGttMapPc = _CgsccpGttMapPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 1),
    _CgsccpGttMapPc_Type()
)
cgsccpGttMapPc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttMapPc.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapPc.setDescription("The point code for GTT MAP entry.")
_CgsccpGttMapSsn_Type = CItpTcSubSystemNumber
_CgsccpGttMapSsn_Object = MibTableColumn
cgsccpGttMapSsn = _CgsccpGttMapSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 2),
    _CgsccpGttMapSsn_Type()
)
cgsccpGttMapSsn.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttMapSsn.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapSsn.setDescription("The subsystem number (SSN) for GTT MAP entry.")
_CgsccpGttMapDisplayPC_Type = CItpTcDisplayPC
_CgsccpGttMapDisplayPC_Object = MibTableColumn
cgsccpGttMapDisplayPC = _CgsccpGttMapDisplayPC_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 3),
    _CgsccpGttMapDisplayPC_Type()
)
cgsccpGttMapDisplayPC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapDisplayPC.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapDisplayPC.setDescription("The MAP point code in display format.")
_CgsccpGttMapDisplaySS_Type = CgsccpGttDisplaySS
_CgsccpGttMapDisplaySS_Object = MibTableColumn
cgsccpGttMapDisplaySS = _CgsccpGttMapDisplaySS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 4),
    _CgsccpGttMapDisplaySS_Type()
)
cgsccpGttMapDisplaySS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapDisplaySS.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapDisplaySS.setDescription("The MAP subsystem number in display format.")
_CgsccpGttMapType_Type = CgsccpGttMapType
_CgsccpGttMapType_Object = MibTableColumn
cgsccpGttMapType = _CgsccpGttMapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 5),
    _CgsccpGttMapType_Type()
)
cgsccpGttMapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttMapType.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapType.setDescription("The GTT MAP subsystem type.")
_CgsccpGttMapPcStatus_Type = CgsccpGttMapPcStatus
_CgsccpGttMapPcStatus_Object = MibTableColumn
cgsccpGttMapPcStatus = _CgsccpGttMapPcStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 6),
    _CgsccpGttMapPcStatus_Type()
)
cgsccpGttMapPcStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapPcStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapPcStatus.setDescription("The GTT MAP point code status.")
_CgsccpGttMapSsStatus_Type = CgsccpGttMapSsStatus
_CgsccpGttMapSsStatus_Object = MibTableColumn
cgsccpGttMapSsStatus = _CgsccpGttMapSsStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 7),
    _CgsccpGttMapSsStatus_Type()
)
cgsccpGttMapSsStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapSsStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapSsStatus.setDescription("The GTT MAP subsystem status.")
_CgsccpGttMapMultInd_Type = CgsccpGttMultInd
_CgsccpGttMapMultInd_Object = MibTableColumn
cgsccpGttMapMultInd = _CgsccpGttMapMultInd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 8),
    _CgsccpGttMapMultInd_Type()
)
cgsccpGttMapMultInd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttMapMultInd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapMultInd.setDescription("The GTT mated application multiplicity indicator.")


class _CgsccpGttMapBackupPc_Type(CItpTcPointCode):
    """Custom type cgsccpGttMapBackupPc based on CItpTcPointCode"""
    defaultValue = 0


_CgsccpGttMapBackupPc_Type.__name__ = "CItpTcPointCode"
_CgsccpGttMapBackupPc_Object = MibTableColumn
cgsccpGttMapBackupPc = _CgsccpGttMapBackupPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 9),
    _CgsccpGttMapBackupPc_Type()
)
cgsccpGttMapBackupPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttMapBackupPc.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapBackupPc.setDescription("The backup point code for the mated Application. The special value of zero indicates that no backup point code has been specified.")


class _CgsccpGttMapBackupSsn_Type(CItpTcSubSystemNumber):
    """Custom type cgsccpGttMapBackupSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CgsccpGttMapBackupSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CgsccpGttMapBackupSsn_Object = MibTableColumn
cgsccpGttMapBackupSsn = _CgsccpGttMapBackupSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 10),
    _CgsccpGttMapBackupSsn_Type()
)
cgsccpGttMapBackupSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttMapBackupSsn.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapBackupSsn.setDescription("The backup subsystem number for the mated Application. The special value of zero indicates that no backup subsystem number has been specified.")


class _CgsccpGttMapConPcList_Type(CgsccpConPcListName):
    """Custom type cgsccpGttMapConPcList based on CgsccpConPcListName"""
    defaultValue = OctetString("")


_CgsccpGttMapConPcList_Type.__name__ = "CgsccpConPcListName"
_CgsccpGttMapConPcList_Object = MibTableColumn
cgsccpGttMapConPcList = _CgsccpGttMapConPcList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 11),
    _CgsccpGttMapConPcList_Type()
)
cgsccpGttMapConPcList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttMapConPcList.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapConPcList.setDescription("The concerned point code list for the mated Application. The null string indicates that no concerned point code list has been specified.")


class _CgsccpGttMapReRouteOnCong_Type(TruthValue):
    """Custom type cgsccpGttMapReRouteOnCong based on TruthValue"""
    defaultValue = 2


_CgsccpGttMapReRouteOnCong_Type.__name__ = "TruthValue"
_CgsccpGttMapReRouteOnCong_Object = MibTableColumn
cgsccpGttMapReRouteOnCong = _CgsccpGttMapReRouteOnCong_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 12),
    _CgsccpGttMapReRouteOnCong_Type()
)
cgsccpGttMapReRouteOnCong.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttMapReRouteOnCong.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapReRouteOnCong.setDescription("The GTT Mated App re-route on congestion truth value. 'true' Re-routing on congestion is enabled. 'false' Re-routing on congestion is disabled.")


class _CgsccpGttMapAdjacent_Type(TruthValue):
    """Custom type cgsccpGttMapAdjacent based on TruthValue"""
    defaultValue = 2


_CgsccpGttMapAdjacent_Type.__name__ = "TruthValue"
_CgsccpGttMapAdjacent_Object = MibTableColumn
cgsccpGttMapAdjacent = _CgsccpGttMapAdjacent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 13),
    _CgsccpGttMapAdjacent_Type()
)
cgsccpGttMapAdjacent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttMapAdjacent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapAdjacent.setDescription("The GTT Mated App Point Code adjacent truth value. 'true' Indicates that MAP PC is adjacent. 'false' Indicates that MAP PC is not adjacent.")
_CgsccpGttMapLastSsUsed_Type = TruthValue
_CgsccpGttMapLastSsUsed_Object = MibTableColumn
cgsccpGttMapLastSsUsed = _CgsccpGttMapLastSsUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 14),
    _CgsccpGttMapLastSsUsed_Type()
)
cgsccpGttMapLastSsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapLastSsUsed.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapLastSsUsed.setDescription("The GTT MAP last subsystem used truth value. 'true' It is the last used subsystem. 'false' It is not the last used subsystem.")
_CgsccpGttMapUsed_Type = Counter32
_CgsccpGttMapUsed_Object = MibTableColumn
cgsccpGttMapUsed = _CgsccpGttMapUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 15),
    _CgsccpGttMapUsed_Type()
)
cgsccpGttMapUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapUsed.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapUsed.setUnits("messages")
if mibBuilder.loadTexts:
    cgsccpGttMapUsed.setDescription("This counter is incremented every time a message is routed by the GTT Mated Application.")
_CgsccpGttMapAltUsed_Type = Counter32
_CgsccpGttMapAltUsed_Object = MibTableColumn
cgsccpGttMapAltUsed = _CgsccpGttMapAltUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 16),
    _CgsccpGttMapAltUsed_Type()
)
cgsccpGttMapAltUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapAltUsed.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapAltUsed.setUnits("messages")
if mibBuilder.loadTexts:
    cgsccpGttMapAltUsed.setReference("ANSI GR-82-CORE 6.4.2 System Total Measurements Item 12.")
if mibBuilder.loadTexts:
    cgsccpGttMapAltUsed.setDescription("This counter is incremented every time a message is re-routed on congestion by the GTT Mated Application.")
_CgsccpGttMapSccpUnavail_Type = Counter32
_CgsccpGttMapSccpUnavail_Object = MibTableColumn
cgsccpGttMapSccpUnavail = _CgsccpGttMapSccpUnavail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 17),
    _CgsccpGttMapSccpUnavail_Type()
)
cgsccpGttMapSccpUnavail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapSccpUnavail.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapSccpUnavail.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgsccpGttMapSccpUnavail.setDescription("This counter is incremented every time a SCCP is unavailable at the GTT Mated Application.")
_CgsccpGttMapQ752T7E3Fail_Type = Counter32
_CgsccpGttMapQ752T7E3Fail_Object = MibTableColumn
cgsccpGttMapQ752T7E3Fail = _CgsccpGttMapQ752T7E3Fail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 18),
    _CgsccpGttMapQ752T7E3Fail_Type()
)
cgsccpGttMapQ752T7E3Fail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E3Fail.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E3Fail.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E3Fail.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 3")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E3Fail.setDescription("This counter is incremented every time a the MTP3 layer failed at the GTT Mated Application.")
_CgsccpGttMapQ752T7E3Un_Type = Counter32
_CgsccpGttMapQ752T7E3Un_Object = MibTableColumn
cgsccpGttMapQ752T7E3Un = _CgsccpGttMapQ752T7E3Un_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 19),
    _CgsccpGttMapQ752T7E3Un_Type()
)
cgsccpGttMapQ752T7E3Un.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E3Un.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E3Un.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E3Un.setDescription("This counter is incremented every time a point code is unavailable at the GTT Mated Application.")
_CgsccpGttMapQ752T7E4_Type = Counter32
_CgsccpGttMapQ752T7E4_Object = MibTableColumn
cgsccpGttMapQ752T7E4 = _CgsccpGttMapQ752T7E4_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 20),
    _CgsccpGttMapQ752T7E4_Type()
)
cgsccpGttMapQ752T7E4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E4.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E4.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E4.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 4")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E4.setDescription("This counter is incremented every time a point code is congested at the GTT Mated Application.")
_CgsccpGttMapQ752T7E5_Type = Counter32
_CgsccpGttMapQ752T7E5_Object = MibTableColumn
cgsccpGttMapQ752T7E5 = _CgsccpGttMapQ752T7E5_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 21),
    _CgsccpGttMapQ752T7E5_Type()
)
cgsccpGttMapQ752T7E5.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E5.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E5.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E5.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 5")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E5.setDescription("This counter is incremented every time a subsystem is unavailable at the GTT Mated Application.")
_CgsccpGttMapQ752T7E6_Type = Counter32
_CgsccpGttMapQ752T7E6_Object = MibTableColumn
cgsccpGttMapQ752T7E6 = _CgsccpGttMapQ752T7E6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 22),
    _CgsccpGttMapQ752T7E6_Type()
)
cgsccpGttMapQ752T7E6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E6.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E6.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E6.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 6")
if mibBuilder.loadTexts:
    cgsccpGttMapQ752T7E6.setDescription("This counter is incremented every time a subsystem is congested at the GTT Mated Application.")


class _CgsccpGttMapRefCount_Type(Gauge32):
    """Custom type cgsccpGttMapRefCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CgsccpGttMapRefCount_Type.__name__ = "Gauge32"
_CgsccpGttMapRefCount_Object = MibTableColumn
cgsccpGttMapRefCount = _CgsccpGttMapRefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 23),
    _CgsccpGttMapRefCount_Type()
)
cgsccpGttMapRefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapRefCount.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapRefCount.setDescription("The number of global title addresses referring to this MAP entry.")
_CgsccpGttMapCongStatus_Type = CgsccpGttMapCongStatus
_CgsccpGttMapCongStatus_Object = MibTableColumn
cgsccpGttMapCongStatus = _CgsccpGttMapCongStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 24),
    _CgsccpGttMapCongStatus_Type()
)
cgsccpGttMapCongStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapCongStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapCongStatus.setDescription("The status of congestion level for this MAP point code.")
_CgsccpGttMapRowStatus_Type = RowStatus
_CgsccpGttMapRowStatus_Object = MibTableColumn
cgsccpGttMapRowStatus = _CgsccpGttMapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 25),
    _CgsccpGttMapRowStatus_Type()
)
cgsccpGttMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttMapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpGttMapTable following the RowStatus textual convention.")
_CgsccpGttMapCongLvl1_Type = Counter32
_CgsccpGttMapCongLvl1_Object = MibTableColumn
cgsccpGttMapCongLvl1 = _CgsccpGttMapCongLvl1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 26),
    _CgsccpGttMapCongLvl1_Type()
)
cgsccpGttMapCongLvl1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapCongLvl1.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapCongLvl1.setDescription("This counter is incremented every time a congestion of level 1 is experienced by the remote Signalling point corresponding to this MAP entry.")
_CgsccpGttMapCongLvl2_Type = Counter32
_CgsccpGttMapCongLvl2_Object = MibTableColumn
cgsccpGttMapCongLvl2 = _CgsccpGttMapCongLvl2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 27),
    _CgsccpGttMapCongLvl2_Type()
)
cgsccpGttMapCongLvl2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapCongLvl2.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapCongLvl2.setDescription("This counter is incremented every time a congestion of level 2 is experienced by the remote Signalling point corresponding to this MAP entry.")
_CgsccpGttMapCongLvl3_Type = Counter32
_CgsccpGttMapCongLvl3_Object = MibTableColumn
cgsccpGttMapCongLvl3 = _CgsccpGttMapCongLvl3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 28),
    _CgsccpGttMapCongLvl3_Type()
)
cgsccpGttMapCongLvl3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapCongLvl3.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapCongLvl3.setDescription("This counter is incremented every time a congestion of level 3 is experienced by the remote Signalling point corresponding to this MAP entry.")
_CgsccpGttMapSSPRcvd_Type = Counter32
_CgsccpGttMapSSPRcvd_Object = MibTableColumn
cgsccpGttMapSSPRcvd = _CgsccpGttMapSSPRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 29),
    _CgsccpGttMapSSPRcvd_Type()
)
cgsccpGttMapSSPRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapSSPRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapSSPRcvd.setDescription("This counter is incremented every time a subsystem prohibited message is received from the remote Signalling point corresponding to this MAP entry.")
_CgsccpGttMapSSARcvd_Type = Counter32
_CgsccpGttMapSSARcvd_Object = MibTableColumn
cgsccpGttMapSSARcvd = _CgsccpGttMapSSARcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 4, 1, 1, 30),
    _CgsccpGttMapSSARcvd_Type()
)
cgsccpGttMapSSARcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttMapSSARcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttMapSSARcvd.setDescription("This counter is incremented every time a subsystem allowed message is received from the remote Signalling point corresponding to this MAP entry.")
_CgsccpGttSel_ObjectIdentity = ObjectIdentity
cgsccpGttSel = _CgsccpGttSel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5)
)
_CgsccpGttSelTable_Object = MibTable
cgsccpGttSelTable = _CgsccpGttSelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttSelTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelTable.setDescription("A table of SCCP GTT Selector entries.")
_CgsccpGttSelTableEntry_Object = MibTableRow
cgsccpGttSelTableEntry = _CgsccpGttSelTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1)
)
cgsccpGttSelTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttSelTT"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttSelNAI"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttSelNP"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttSelGTI"),
)
if mibBuilder.loadTexts:
    cgsccpGttSelTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelTableEntry.setDescription("A list of SCCP GTT Selector attributes.")
_CgsccpGttSelTT_Type = CgsccpGttTransType
_CgsccpGttSelTT_Object = MibTableColumn
cgsccpGttSelTT = _CgsccpGttSelTT_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 1),
    _CgsccpGttSelTT_Type()
)
cgsccpGttSelTT.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttSelTT.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelTT.setDescription("Translation Type (TT) for this GTT Selector.")
_CgsccpGttSelNAI_Type = CItpTcNAI
_CgsccpGttSelNAI_Object = MibTableColumn
cgsccpGttSelNAI = _CgsccpGttSelNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 2),
    _CgsccpGttSelNAI_Type()
)
cgsccpGttSelNAI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttSelNAI.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelNAI.setDescription("Nature of Address Indicator (NAI) for GTT Selector.")
_CgsccpGttSelNP_Type = CItpTcNumberingPlan
_CgsccpGttSelNP_Object = MibTableColumn
cgsccpGttSelNP = _CgsccpGttSelNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 3),
    _CgsccpGttSelNP_Type()
)
cgsccpGttSelNP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttSelNP.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelNP.setDescription("Numbering Plan (NP) for this GTT Selector.")
_CgsccpGttSelGTI_Type = CgsccpGttGlobalTitleInd
_CgsccpGttSelGTI_Object = MibTableColumn
cgsccpGttSelGTI = _CgsccpGttSelGTI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 4),
    _CgsccpGttSelGTI_Type()
)
cgsccpGttSelGTI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttSelGTI.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelGTI.setDescription("Global Title Indicator (GTI) for this GTT Selector.")
_CgsccpGttSelName_Type = CgsccpGttSelName
_CgsccpGttSelName_Object = MibTableColumn
cgsccpGttSelName = _CgsccpGttSelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 5),
    _CgsccpGttSelName_Type()
)
cgsccpGttSelName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttSelName.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelName.setDescription("The name of the GTT selector.")
_CgsccpGttSelNumPerf_Type = Counter32
_CgsccpGttSelNumPerf_Object = MibTableColumn
cgsccpGttSelNumPerf = _CgsccpGttSelNumPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 6),
    _CgsccpGttSelNumPerf_Type()
)
cgsccpGttSelNumPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttSelNumPerf.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelNumPerf.setDescription("This counter is incremented every time a global title translations is performed using this GTT Selector.")
_CgsccpGttQ752T7E2_Type = Counter32
_CgsccpGttQ752T7E2_Object = MibTableColumn
cgsccpGttQ752T7E2 = _CgsccpGttQ752T7E2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 7),
    _CgsccpGttQ752T7E2_Type()
)
cgsccpGttQ752T7E2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttQ752T7E2.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttQ752T7E2.setReference("Q752 - Monitoring and measurements for SS7 Network table 7 entry 2. ANSI GR-82-CORE 6.4.2 System Total Measurements Item 10.")
if mibBuilder.loadTexts:
    cgsccpGttQ752T7E2.setDescription("This counter is incremented every time a global title title translations was required and a selector was not found.")


class _CgsccpGttSelQOS_Type(CgsccpGttQOS):
    """Custom type cgsccpGttSelQOS based on CgsccpGttQOS"""
    defaultValue = 255


_CgsccpGttSelQOS_Type.__name__ = "CgsccpGttQOS"
_CgsccpGttSelQOS_Object = MibTableColumn
cgsccpGttSelQOS = _CgsccpGttSelQOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 8),
    _CgsccpGttSelQOS_Type()
)
cgsccpGttSelQOS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttSelQOS.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelQOS.setDescription("The SCCP GTT Selector specifies the QOS.")


class _CgsccpGttSelRefCount_Type(Gauge32):
    """Custom type cgsccpGttSelRefCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CgsccpGttSelRefCount_Type.__name__ = "Gauge32"
_CgsccpGttSelRefCount_Object = MibTableColumn
cgsccpGttSelRefCount = _CgsccpGttSelRefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 9),
    _CgsccpGttSelRefCount_Type()
)
cgsccpGttSelRefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttSelRefCount.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelRefCount.setDescription("The number of entries in the global title addresses that belong to this selector.")


class _CgsccpGttSelPrePrefConv_Type(CgsccpGttPrefName):
    """Custom type cgsccpGttSelPrePrefConv based on CgsccpGttPrefName"""
    defaultValue = OctetString("")


_CgsccpGttSelPrePrefConv_Type.__name__ = "CgsccpGttPrefName"
_CgsccpGttSelPrePrefConv_Object = MibTableColumn
cgsccpGttSelPrePrefConv = _CgsccpGttSelPrePrefConv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 10),
    _CgsccpGttSelPrePrefConv_Type()
)
cgsccpGttSelPrePrefConv.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttSelPrePrefConv.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelPrePrefConv.setDescription("The Prefix Conversion Table is used to convert GTA digits. This object specifies that the conversion occurs 'before' global title translation. The null string indicates that a prefix conversion table has not been specified.")


class _CgsccpGttSelPostPrefConv_Type(CgsccpGttPrefName):
    """Custom type cgsccpGttSelPostPrefConv based on CgsccpGttPrefName"""
    defaultValue = OctetString("")


_CgsccpGttSelPostPrefConv_Type.__name__ = "CgsccpGttPrefName"
_CgsccpGttSelPostPrefConv_Object = MibTableColumn
cgsccpGttSelPostPrefConv = _CgsccpGttSelPostPrefConv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 11),
    _CgsccpGttSelPostPrefConv_Type()
)
cgsccpGttSelPostPrefConv.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttSelPostPrefConv.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelPostPrefConv.setDescription("The Post Prefix Conversion Table is used to convert GTA digits. This object specifies that the conversion occurs 'after' global title translation. The null string indicates that a post conversion table has not been specified.")
_CgsccpGttSelRowStatus_Type = RowStatus
_CgsccpGttSelRowStatus_Object = MibTableColumn
cgsccpGttSelRowStatus = _CgsccpGttSelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 12),
    _CgsccpGttSelRowStatus_Type()
)
cgsccpGttSelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttSelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttSelRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpGttSelTable following the RowStatus textual convention.")
_CgsccpGttNextSelName_Type = CgsccpGttSelName
_CgsccpGttNextSelName_Object = MibTableColumn
cgsccpGttNextSelName = _CgsccpGttNextSelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 13),
    _CgsccpGttNextSelName_Type()
)
cgsccpGttNextSelName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttNextSelName.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttNextSelName.setDescription("The name of GTT next selector table.")
_CgsccpGttNextSelRefed_Type = Gauge32
_CgsccpGttNextSelRefed_Object = MibTableColumn
cgsccpGttNextSelRefed = _CgsccpGttNextSelRefed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 5, 1, 1, 14),
    _CgsccpGttNextSelRefed_Type()
)
cgsccpGttNextSelRefed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttNextSelRefed.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttNextSelRefed.setDescription("The counter that table was referenced.")
_CgsccpGttGta_ObjectIdentity = ObjectIdentity
cgsccpGttGta = _CgsccpGttGta_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6)
)
_CgsccpGttGtaTable_Object = MibTable
cgsccpGttGtaTable = _CgsccpGttGtaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttGtaTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaTable.setDescription("A table of SCCP Global Title Address entries.")
_CgsccpGttGtaTableEntry_Object = MibTableRow
cgsccpGttGtaTableEntry = _CgsccpGttGtaTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1)
)
cgsccpGttGtaTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttSelTT"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttSelNAI"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttSelNP"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttSelGTI"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaAddr"),
)
if mibBuilder.loadTexts:
    cgsccpGttGtaTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaTableEntry.setDescription("A list of SCCP Global Title Address attributes.")
_CgsccpGttGtaAddr_Type = CItpTcGtaLongAddr
_CgsccpGttGtaAddr_Object = MibTableColumn
cgsccpGttGtaAddr = _CgsccpGttGtaAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 1),
    _CgsccpGttGtaAddr_Type()
)
cgsccpGttGtaAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttGtaAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaAddr.setDescription("The Global Title Address is 8 octets of the Called Party Address (CDPA).")
_CgsccpGttGtaSelName_Type = CgsccpGttSelName
_CgsccpGttGtaSelName_Object = MibTableColumn
cgsccpGttGtaSelName = _CgsccpGttGtaSelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 2),
    _CgsccpGttGtaSelName_Type()
)
cgsccpGttGtaSelName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaSelName.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaSelName.setDescription("The Global Title Address selector name from cgsccpGttSelTable.")
_CgsccpGttGtaResType_Type = CgsccpGttGtaResType
_CgsccpGttGtaResType_Object = MibTableColumn
cgsccpGttGtaResType = _CgsccpGttGtaResType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 3),
    _CgsccpGttGtaResType_Type()
)
cgsccpGttGtaResType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaResType.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaResType.setDescription("The SCCP Global Title Translation result type.")


class _CgsccpGttGtaResPc_Type(CItpTcPointCode):
    """Custom type cgsccpGttGtaResPc based on CItpTcPointCode"""
    defaultValue = 0


_CgsccpGttGtaResPc_Type.__name__ = "CItpTcPointCode"
_CgsccpGttGtaResPc_Object = MibTableColumn
cgsccpGttGtaResPc = _CgsccpGttGtaResPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 4),
    _CgsccpGttGtaResPc_Type()
)
cgsccpGttGtaResPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaResPc.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaResPc.setDescription("When the GTA translates to a point code, it has a valid point code and cgsccpGttGtaResType is 'pc'. Otherwise it is zero.")


class _CgsccpGttGtaResMap_Type(CItpTcPointCode):
    """Custom type cgsccpGttGtaResMap based on CItpTcPointCode"""
    defaultValue = 0


_CgsccpGttGtaResMap_Type.__name__ = "CItpTcPointCode"
_CgsccpGttGtaResMap_Object = MibTableColumn
cgsccpGttGtaResMap = _CgsccpGttGtaResMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 5),
    _CgsccpGttGtaResMap_Type()
)
cgsccpGttGtaResMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaResMap.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaResMap.setDescription("When the GTA translates to a point code and an optional SSN, it has a valid point code and cgsccpGttGtaResType is 'pcssn'. Otherwise it is zero.")


class _CgsccpGttGtaResAppGroup_Type(CgsccpGttAppName):
    """Custom type cgsccpGttGtaResAppGroup based on CgsccpGttAppName"""
    defaultValue = OctetString("")


_CgsccpGttGtaResAppGroup_Type.__name__ = "CgsccpGttAppName"
_CgsccpGttGtaResAppGroup_Object = MibTableColumn
cgsccpGttGtaResAppGroup = _CgsccpGttGtaResAppGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 6),
    _CgsccpGttGtaResAppGroup_Type()
)
cgsccpGttGtaResAppGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaResAppGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaResAppGroup.setDescription("When the GTA translates to an application group, it has a valid application group name and cgsccpGttGtaResType is 'app'. The null string indicates that an application group has not been specified.")
_CgsccpGttGtaTTorSSN_Type = CItpTcTranslationType
_CgsccpGttGtaTTorSSN_Object = MibTableColumn
cgsccpGttGtaTTorSSN = _CgsccpGttGtaTTorSSN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 7),
    _CgsccpGttGtaTTorSSN_Type()
)
cgsccpGttGtaTTorSSN.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaTTorSSN.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaTTorSSN.setDescription("When this object is 'tt', the object cgsccpGttGtaTTorSSNvalue specifies the SCCP GTT Translation Type (TT). When this object is 'ssn', the object cgsccpGttGtaTTorSSNvalue specifies the SCCP SubSystem Number (SSN).")


class _CgsccpGttGtaTTorSSNvalue_Type(Unsigned32):
    """Custom type cgsccpGttGtaTTorSSNvalue based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CgsccpGttGtaTTorSSNvalue_Type.__name__ = "Unsigned32"
_CgsccpGttGtaTTorSSNvalue_Object = MibTableColumn
cgsccpGttGtaTTorSSNvalue = _CgsccpGttGtaTTorSSNvalue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 8),
    _CgsccpGttGtaTTorSSNvalue_Type()
)
cgsccpGttGtaTTorSSNvalue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaTTorSSNvalue.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaTTorSSNvalue.setDescription("This object specifies SCCP GTT Translation Type (TT) value when cgsccpGttGtaTTorSSN is 'tt'. It specifies SCCP SubSystem Number (SSN) value when cgsccpGttGtaTTorSSN is 'ssn'. A zero value specifies that the TT or the SSN is not applicable for this GTA entry.")
_CgsccpGttGtaRoutingInd_Type = CgsccpGttRoutingInd
_CgsccpGttGtaRoutingInd_Object = MibTableColumn
cgsccpGttGtaRoutingInd = _CgsccpGttGtaRoutingInd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 9),
    _CgsccpGttGtaRoutingInd_Type()
)
cgsccpGttGtaRoutingInd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaRoutingInd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaRoutingInd.setDescription("The SCCP GTT GTA specifies the routing indicator. When cgsccpGttGtaResType is 'pc' or 'pcssn', this object has a valid routing indicator. When cgsccpGttGtaResType is 'app' or 'as', the routing indicator is not applicable.")


class _CgsccpGttGtaQOS_Type(CgsccpGttQOS):
    """Custom type cgsccpGttGtaQOS based on CgsccpGttQOS"""
    defaultValue = 255


_CgsccpGttGtaQOS_Type.__name__ = "CgsccpGttQOS"
_CgsccpGttGtaQOS_Object = MibTableColumn
cgsccpGttGtaQOS = _CgsccpGttGtaQOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 10),
    _CgsccpGttGtaQOS_Type()
)
cgsccpGttGtaQOS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaQOS.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaQOS.setDescription("The SCCP GTT GTA specifies the QOS.")
_CgsccpGttGtaAddrDisp_Type = CItpTcGtaLongDisplay
_CgsccpGttGtaAddrDisp_Object = MibTableColumn
cgsccpGttGtaAddrDisp = _CgsccpGttGtaAddrDisp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 11),
    _CgsccpGttGtaAddrDisp_Type()
)
cgsccpGttGtaAddrDisp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttGtaAddrDisp.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaAddrDisp.setDescription("The ASCII display string of Global Title Address up to 64 hex digits of the Called Party Address (CDPA). A zero length string specifies a default GTA value for the selector.")
_CgsccpGttGtaAddrLen_Type = CItpTcGtaLongDisplayLen
_CgsccpGttGtaAddrLen_Object = MibTableColumn
cgsccpGttGtaAddrLen = _CgsccpGttGtaAddrLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 12),
    _CgsccpGttGtaAddrLen_Type()
)
cgsccpGttGtaAddrLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttGtaAddrLen.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaAddrLen.setDescription("The number of hex digits in the Global Title Address of the Called Party Address (CDPA). For a default GTA, the address length is zero.")


class _CgsccpGttGtaAsName_Type(CItpTcXuaName):
    """Custom type cgsccpGttGtaAsName based on CItpTcXuaName"""
    defaultValue = OctetString("")


_CgsccpGttGtaAsName_Type.__name__ = "CItpTcXuaName"
_CgsccpGttGtaAsName_Object = MibTableColumn
cgsccpGttGtaAsName = _CgsccpGttGtaAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 13),
    _CgsccpGttGtaAsName_Type()
)
cgsccpGttGtaAsName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaAsName.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaAsName.setDescription("The Application Server (AS) name specified by the GTA. It is valid only when cgsccpGttGtaResType is 'as'. Otherwise it is a zero length string. The null string indicates that a application server name has not been specified.")
_CgsccpGttGtaRowStatus_Type = RowStatus
_CgsccpGttGtaRowStatus_Object = MibTableColumn
cgsccpGttGtaRowStatus = _CgsccpGttGtaRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 14),
    _CgsccpGttGtaRowStatus_Type()
)
cgsccpGttGtaRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpGttGtaTable following the RowStatus textual convention.")
_CgsccpGttGtaNetwork_Type = CItpTcNetworkName
_CgsccpGttGtaNetwork_Object = MibTableColumn
cgsccpGttGtaNetwork = _CgsccpGttGtaNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 6, 1, 1, 15),
    _CgsccpGttGtaNetwork_Type()
)
cgsccpGttGtaNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttGtaNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttGtaNetwork.setDescription("The processing of global title translation may result in a packet being transferred from one network to another. This object specifies the target network.")
_CgsccpGttAppGr_ObjectIdentity = ObjectIdentity
cgsccpGttAppGr = _CgsccpGttAppGr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7)
)
_CgsccpGttAppGrTable_Object = MibTable
cgsccpGttAppGrTable = _CgsccpGttAppGrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttAppGrTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrTable.setDescription("A table of SCCP GTT Application Group Table entries.")
_CgsccpGttAppGrTableEntry_Object = MibTableRow
cgsccpGttAppGrTableEntry = _CgsccpGttAppGrTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1)
)
cgsccpGttAppGrTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrName"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrCost"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrEntNum"),
)
if mibBuilder.loadTexts:
    cgsccpGttAppGrTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrTableEntry.setDescription("A list of SCCP GTT Application Group attributes.")
_CgsccpGttAppGrName_Type = CgsccpGttAppName
_CgsccpGttAppGrName_Object = MibTableColumn
cgsccpGttAppGrName = _CgsccpGttAppGrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 1),
    _CgsccpGttAppGrName_Type()
)
cgsccpGttAppGrName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttAppGrName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrName.setDescription("The GTT Application Group name.")
_CgsccpGttAppGrCost_Type = CgsccpGttAppCost
_CgsccpGttAppGrCost_Object = MibTableColumn
cgsccpGttAppGrCost = _CgsccpGttAppGrCost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 2),
    _CgsccpGttAppGrCost_Type()
)
cgsccpGttAppGrCost.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttAppGrCost.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrCost.setDescription("The cost for the item in the GTT Application Group.")


class _CgsccpGttAppGrEntNum_Type(Unsigned32):
    """Custom type cgsccpGttAppGrEntNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CgsccpGttAppGrEntNum_Type.__name__ = "Unsigned32"
_CgsccpGttAppGrEntNum_Object = MibTableColumn
cgsccpGttAppGrEntNum = _CgsccpGttAppGrEntNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 3),
    _CgsccpGttAppGrEntNum_Type()
)
cgsccpGttAppGrEntNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttAppGrEntNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrEntNum.setDescription("The entry number used to identify each application group entry that have the same cost.")
_CgsccpGttAppGrType_Type = CgsccpGttAppType
_CgsccpGttAppGrType_Object = MibTableColumn
cgsccpGttAppGrType = _CgsccpGttAppGrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 4),
    _CgsccpGttAppGrType_Type()
)
cgsccpGttAppGrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrType.setDescription("The type of the item in the GTT Application Group.")


class _CgsccpGttAppGrPc_Type(CItpTcPointCode):
    """Custom type cgsccpGttAppGrPc based on CItpTcPointCode"""
    defaultValue = 0


_CgsccpGttAppGrPc_Type.__name__ = "CItpTcPointCode"
_CgsccpGttAppGrPc_Object = MibTableColumn
cgsccpGttAppGrPc = _CgsccpGttAppGrPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 5),
    _CgsccpGttAppGrPc_Type()
)
cgsccpGttAppGrPc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrPc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrPc.setDescription("The point code specified by the item in the GTT Application Group. When the cgsccpGttAppGrType object has 'pc' or pcssn' values this object is required when entry is created. Otherwise, this value does not apply and can default to zero.")


class _CgsccpGttAppGrSsn_Type(CItpTcSubSystemNumber):
    """Custom type cgsccpGttAppGrSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CgsccpGttAppGrSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CgsccpGttAppGrSsn_Object = MibTableColumn
cgsccpGttAppGrSsn = _CgsccpGttAppGrSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 6),
    _CgsccpGttAppGrSsn_Type()
)
cgsccpGttAppGrSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrSsn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrSsn.setDescription("The subsystem number (SSN) specified by the item in the GTT Application Group. It is valid only when cgsccpGttAppGrType is 'pcssn'. Otherwise it is zero.")
_CgsccpGttAppGrRi_Type = CgsccpGttRoutingInd
_CgsccpGttAppGrRi_Object = MibTableColumn
cgsccpGttAppGrRi = _CgsccpGttAppGrRi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 7),
    _CgsccpGttAppGrRi_Type()
)
cgsccpGttAppGrRi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrRi.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrRi.setDescription("The routing indicator (RI) specified by the item in the GTT Application Group.")
_CgsccpGttAppGrMult_Type = CgsccpGttMultInd
_CgsccpGttAppGrMult_Object = MibTableColumn
cgsccpGttAppGrMult = _CgsccpGttAppGrMult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 8),
    _CgsccpGttAppGrMult_Type()
)
cgsccpGttAppGrMult.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrMult.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrMult.setDescription("The multiplicity of the GTT Application Group.")


class _CgsccpGttAppGrRefCount_Type(Gauge32):
    """Custom type cgsccpGttAppGrRefCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CgsccpGttAppGrRefCount_Type.__name__ = "Gauge32"
_CgsccpGttAppGrRefCount_Object = MibTableColumn
cgsccpGttAppGrRefCount = _CgsccpGttAppGrRefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 9),
    _CgsccpGttAppGrRefCount_Type()
)
cgsccpGttAppGrRefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttAppGrRefCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrRefCount.setDescription("The number of global title addresses referring to this application group.")


class _CgsccpGttAppGrAsName_Type(CItpTcXuaName):
    """Custom type cgsccpGttAppGrAsName based on CItpTcXuaName"""
    defaultValue = OctetString("")


_CgsccpGttAppGrAsName_Type.__name__ = "CItpTcXuaName"
_CgsccpGttAppGrAsName_Object = MibTableColumn
cgsccpGttAppGrAsName = _CgsccpGttAppGrAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 10),
    _CgsccpGttAppGrAsName_Type()
)
cgsccpGttAppGrAsName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrAsName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrAsName.setDescription("The Application Server (AS) name specified by the item in the GTT Application Group. It is valid only when cgsccpGttAppGrType is 'as'. Otherwise it is a zero length string.")


class _CgsccpGttAppGrNewSsn_Type(CItpTcSubSystemNumber):
    """Custom type cgsccpGttAppGrNewSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CgsccpGttAppGrNewSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CgsccpGttAppGrNewSsn_Object = MibTableColumn
cgsccpGttAppGrNewSsn = _CgsccpGttAppGrNewSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 11),
    _CgsccpGttAppGrNewSsn_Type()
)
cgsccpGttAppGrNewSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrNewSsn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrNewSsn.setDescription("The new subsystem number (SSN) specified by the item in the GTT Application Group. It is valid only when cgsccpGttAppGrType is 'as'. Otherwise it is zero.")
_CgsccpGttAppGrNumUsed_Type = Counter32
_CgsccpGttAppGrNumUsed_Object = MibTableColumn
cgsccpGttAppGrNumUsed = _CgsccpGttAppGrNumUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 12),
    _CgsccpGttAppGrNumUsed_Type()
)
cgsccpGttAppGrNumUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttAppGrNumUsed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrNumUsed.setDescription("The number of times this item in the GTT Application Group is used successfully.")
_CgsccpGttAppGrRowStatus_Type = RowStatus
_CgsccpGttAppGrRowStatus_Object = MibTableColumn
cgsccpGttAppGrRowStatus = _CgsccpGttAppGrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 13),
    _CgsccpGttAppGrRowStatus_Type()
)
cgsccpGttAppGrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpGttAppGrTable following the RowStatus textual convention.")
_CgsccpGttAppGrNetwork_Type = CItpTcNetworkName
_CgsccpGttAppGrNetwork_Object = MibTableColumn
cgsccpGttAppGrNetwork = _CgsccpGttAppGrNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 7, 1, 1, 14),
    _CgsccpGttAppGrNetwork_Type()
)
cgsccpGttAppGrNetwork.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGrNetwork.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttAppGrNetwork.setDescription("The processing of global title translation may result in a packet being transferred from one network to another. This object specifies the target network.")
_CgsccpGttPref_ObjectIdentity = ObjectIdentity
cgsccpGttPref = _CgsccpGttPref_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8)
)
_CgsccpGttPrefTable_Object = MibTable
cgsccpGttPrefTable = _CgsccpGttPrefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttPrefTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefTable.setDescription("A table of SCCP GTT Prefix Conversion Table entries. When a packet with GTA is received, it may need global title translation depending on Translation Type (TT), Numbering Plan (NP), Network Address Indicator (NAI) and Global Title Indicator (GTI) present in the packet. To perform the translation a selector (cgsccpGttSelTable) corresponding to TT, NP, NAI and GTI is used. The selector also specifies prefix conversion of the GTA before (pre) performing the global title translation or after (post) performing the global title translation. A selector can specify any or both (pre and post) prefix conversion tables. The prefix conversion involves matching of GTA digits in the cgsccpGttPrefInAddr and then replacing those digits with the digits in cgsccpGttPrefOutAddr.")
_CgsccpGttPrefTableEntry_Object = MibTableRow
cgsccpGttPrefTableEntry = _CgsccpGttPrefTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1)
)
cgsccpGttPrefTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttPrefName"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttPrefInAddr"),
)
if mibBuilder.loadTexts:
    cgsccpGttPrefTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefTableEntry.setDescription("A list of SCCP GTT Prefix Conversion attributes.")
_CgsccpGttPrefName_Type = CgsccpGttPrefName
_CgsccpGttPrefName_Object = MibTableColumn
cgsccpGttPrefName = _CgsccpGttPrefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1, 1),
    _CgsccpGttPrefName_Type()
)
cgsccpGttPrefName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttPrefName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefName.setDescription("The GTT Prefix Conversion table name.")
_CgsccpGttPrefInAddr_Type = CItpTcGtaLongAddr
_CgsccpGttPrefInAddr_Object = MibTableColumn
cgsccpGttPrefInAddr = _CgsccpGttPrefInAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1, 2),
    _CgsccpGttPrefInAddr_Type()
)
cgsccpGttPrefInAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttPrefInAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefInAddr.setDescription("If the GTA of the Called Party Address (CDPA) matches the digits in this object, then the prefix conversion is performed.")
_CgsccpGttPrefOutAddr_Type = CItpTcGtaLongAddr
_CgsccpGttPrefOutAddr_Object = MibTableColumn
cgsccpGttPrefOutAddr = _CgsccpGttPrefOutAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1, 3),
    _CgsccpGttPrefOutAddr_Type()
)
cgsccpGttPrefOutAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPrefOutAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefOutAddr.setDescription("If the GTA of the Called Party Address (CDPA) matches the digits in cgsccpGttPrefInAddr then this object is used in the prefix conversion.")


class _CgsccpGttPrefTblNAI_Type(CItpTcNAI):
    """Custom type cgsccpGttPrefTblNAI based on CItpTcNAI"""
    defaultValue = 253


_CgsccpGttPrefTblNAI_Type.__name__ = "CItpTcNAI"
_CgsccpGttPrefTblNAI_Object = MibTableColumn
cgsccpGttPrefTblNAI = _CgsccpGttPrefTblNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1, 4),
    _CgsccpGttPrefTblNAI_Type()
)
cgsccpGttPrefTblNAI.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPrefTblNAI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefTblNAI.setDescription("Nature of Address Indicator (NAI) for the Prefix Conversion Table.")


class _CgsccpGttPrefTblNP_Type(CItpTcNumberingPlan):
    """Custom type cgsccpGttPrefTblNP based on CItpTcNumberingPlan"""
    defaultValue = 253


_CgsccpGttPrefTblNP_Type.__name__ = "CItpTcNumberingPlan"
_CgsccpGttPrefTblNP_Object = MibTableColumn
cgsccpGttPrefTblNP = _CgsccpGttPrefTblNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1, 5),
    _CgsccpGttPrefTblNP_Type()
)
cgsccpGttPrefTblNP.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPrefTblNP.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefTblNP.setDescription("Numbering Plan (NP) for the Prefix Conversion Table.")


class _CgsccpGttPrefItemNAI_Type(CItpTcNAI):
    """Custom type cgsccpGttPrefItemNAI based on CItpTcNAI"""
    defaultValue = 253


_CgsccpGttPrefItemNAI_Type.__name__ = "CItpTcNAI"
_CgsccpGttPrefItemNAI_Object = MibTableColumn
cgsccpGttPrefItemNAI = _CgsccpGttPrefItemNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1, 6),
    _CgsccpGttPrefItemNAI_Type()
)
cgsccpGttPrefItemNAI.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPrefItemNAI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefItemNAI.setDescription("Nature of Address Indicator (NAI) for the current item in this Prefix Conversion Table.")


class _CgsccpGttPrefItemNP_Type(CItpTcNumberingPlan):
    """Custom type cgsccpGttPrefItemNP based on CItpTcNumberingPlan"""
    defaultValue = 253


_CgsccpGttPrefItemNP_Type.__name__ = "CItpTcNumberingPlan"
_CgsccpGttPrefItemNP_Object = MibTableColumn
cgsccpGttPrefItemNP = _CgsccpGttPrefItemNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1, 7),
    _CgsccpGttPrefItemNP_Type()
)
cgsccpGttPrefItemNP.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPrefItemNP.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefItemNP.setDescription("Numbering Plan (NP) for the current item in this Prefix Conversion Table.")
_CgsccpGttPrefRowStatus_Type = RowStatus
_CgsccpGttPrefRowStatus_Object = MibTableColumn
cgsccpGttPrefRowStatus = _CgsccpGttPrefRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 8, 1, 1, 8),
    _CgsccpGttPrefRowStatus_Type()
)
cgsccpGttPrefRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPrefRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsccpGttPrefRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpGttPrefTable following the RowStatus textual convention.")
_CgsccpGttTranslate_ObjectIdentity = ObjectIdentity
cgsccpGttTranslate = _CgsccpGttTranslate_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 9)
)
_CgsccpGttTranslateTable_Object = MibTable
cgsccpGttTranslateTable = _CgsccpGttTranslateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 9, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttTranslateTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslateTable.setReference("ANSI GR-82-CORE 6.4.5 Processor Measurements Item 2.")
if mibBuilder.loadTexts:
    cgsccpGttTranslateTable.setDescription("The translate table contains a history of the number of global title packets that were translated on the various processors enabled for this function. The ability to translate GTT is critical to many SS7 functions. This table provides peak utilization to allow planning of maximum load on SS7 network.")
_CgsccpGttTranslateTableEntry_Object = MibTableRow
cgsccpGttTranslateTableEntry = _CgsccpGttTranslateTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 9, 1, 1)
)
cgsccpGttTranslateTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslateSlot"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslateEntry"),
)
if mibBuilder.loadTexts:
    cgsccpGttTranslateTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslateTableEntry.setDescription("A list of global title translate statistics.")


class _CgsccpGttTranslateSlot_Type(Unsigned32):
    """Custom type cgsccpGttTranslateSlot based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CgsccpGttTranslateSlot_Type.__name__ = "Unsigned32"
_CgsccpGttTranslateSlot_Object = MibTableColumn
cgsccpGttTranslateSlot = _CgsccpGttTranslateSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 9, 1, 1, 1),
    _CgsccpGttTranslateSlot_Type()
)
cgsccpGttTranslateSlot.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttTranslateSlot.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslateSlot.setDescription("The slot number containing the CPU that is performing Global Title translation.")


class _CgsccpGttTranslateEntry_Type(Unsigned32):
    """Custom type cgsccpGttTranslateEntry based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CgsccpGttTranslateEntry_Type.__name__ = "Unsigned32"
_CgsccpGttTranslateEntry_Object = MibTableColumn
cgsccpGttTranslateEntry = _CgsccpGttTranslateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 9, 1, 1, 2),
    _CgsccpGttTranslateEntry_Type()
)
cgsccpGttTranslateEntry.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttTranslateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslateEntry.setDescription("The entry number. Each entry represents a period of time as specified by the cgsccpGttTranslatePeriod object. The entries are ordered from old to new.")


class _CgsccpGttTranslateRate_Type(Gauge32):
    """Custom type cgsccpGttTranslateRate based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CgsccpGttTranslateRate_Type.__name__ = "Gauge32"
_CgsccpGttTranslateRate_Object = MibTableColumn
cgsccpGttTranslateRate = _CgsccpGttTranslateRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 9, 1, 1, 3),
    _CgsccpGttTranslateRate_Type()
)
cgsccpGttTranslateRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttTranslateRate.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslateRate.setDescription("During each interval the rate of global title translations is calculated every second. This object is the highest rate of global title translation encountered in the interval specified by the cgsccpGttTranslatePeriod object.")
_CgsccpGttTranslateTS_Type = TimeStamp
_CgsccpGttTranslateTS_Object = MibTableColumn
cgsccpGttTranslateTS = _CgsccpGttTranslateTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 9, 1, 1, 4),
    _CgsccpGttTranslateTS_Type()
)
cgsccpGttTranslateTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttTranslateTS.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslateTS.setDescription("This timestamp indicates when time period ended for this sample.")
_CgsccpGttTranslatePhysicalIndex_Type = EntPhysicalIndexOrZero
_CgsccpGttTranslatePhysicalIndex_Object = MibTableColumn
cgsccpGttTranslatePhysicalIndex = _CgsccpGttTranslatePhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 9, 1, 1, 5),
    _CgsccpGttTranslatePhysicalIndex_Type()
)
cgsccpGttTranslatePhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttTranslatePhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttTranslatePhysicalIndex.setDescription("The entPhysicalIndex of the physical entity for which the statistics in this entry are maintained. The physical entity can be a CPU chip, a group of CPUs, a CPU card etc. The exact type of this entity is described by its entPhysicalVendorType value. If the CPU statistics in this entry correspond to more than one physical entity (or to no physical entity), or if the entPhysicalTable is not supported on the SNMP agent, the value of this object must be zero.")
_CgsccpGttPref2_ObjectIdentity = ObjectIdentity
cgsccpGttPref2 = _CgsccpGttPref2_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10)
)
_CgsccpGttPref2Table_Object = MibTable
cgsccpGttPref2Table = _CgsccpGttPref2Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttPref2Table.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2Table.setDescription("A table of SCCP GTT Prefix Conversion Table entries. This table replaces the cgsccpGttPrefTable tables and allow prefix conversion to be specified per instance. When a packet with GTA is received, it may need global title translation depending on Translation Type (TT), Numbering Plan (NP), Network Address Indicator (NAI) and Global Title Indicator (GTI) present in the packet. To perform the translation a selector (cgsccpGttSelTable) corresponding to TT, NP, NAI and GTI is used. The selector also specifies prefix conversion of the GTA before (pre) performing the global title translation or after (post) performing the global title translation. A selector can specify any or both (pre and post) prefix conversion tables. The prefix conversion involves matching of GTA digits in the cgsccpGttPref2InAddr and then replacing those digits with the digits in cgsccpGttPref2OutAddr.")
_CgsccpGttPref2TableEntry_Object = MibTableRow
cgsccpGttPref2TableEntry = _CgsccpGttPref2TableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1)
)
cgsccpGttPref2TableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2Name"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2InAddr"),
)
if mibBuilder.loadTexts:
    cgsccpGttPref2TableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2TableEntry.setDescription("A list of SCCP GTT Prefix Conversion attributes.")
_CgsccpGttPref2Name_Type = CgsccpGttPrefName
_CgsccpGttPref2Name_Object = MibTableColumn
cgsccpGttPref2Name = _CgsccpGttPref2Name_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 1),
    _CgsccpGttPref2Name_Type()
)
cgsccpGttPref2Name.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttPref2Name.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2Name.setDescription("The GTT Prefix Conversion table name.")
_CgsccpGttPref2InAddr_Type = CItpTcGtaLongAddr
_CgsccpGttPref2InAddr_Object = MibTableColumn
cgsccpGttPref2InAddr = _CgsccpGttPref2InAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 2),
    _CgsccpGttPref2InAddr_Type()
)
cgsccpGttPref2InAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttPref2InAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2InAddr.setDescription("If the GTA of the Called Party Address (CDPA) matches the digits in this object, then the prefix conversion is performed.")
_CgsccpGttPref2OutAddr_Type = CItpTcGtaLongAddr
_CgsccpGttPref2OutAddr_Object = MibTableColumn
cgsccpGttPref2OutAddr = _CgsccpGttPref2OutAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 3),
    _CgsccpGttPref2OutAddr_Type()
)
cgsccpGttPref2OutAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPref2OutAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2OutAddr.setDescription("If the GTA of the Called Party Address (CDPA) matches the digits in cgsccpGttPref2InAddr then this object is used in the prefix conversion.")


class _CgsccpGttPref2TblNAI_Type(CItpTcNAI):
    """Custom type cgsccpGttPref2TblNAI based on CItpTcNAI"""
    defaultValue = 253


_CgsccpGttPref2TblNAI_Type.__name__ = "CItpTcNAI"
_CgsccpGttPref2TblNAI_Object = MibTableColumn
cgsccpGttPref2TblNAI = _CgsccpGttPref2TblNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 4),
    _CgsccpGttPref2TblNAI_Type()
)
cgsccpGttPref2TblNAI.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPref2TblNAI.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2TblNAI.setDescription("Nature of Address Indicator (NAI) for the Prefix Conversion Table.")


class _CgsccpGttPref2TblNP_Type(CItpTcNumberingPlan):
    """Custom type cgsccpGttPref2TblNP based on CItpTcNumberingPlan"""
    defaultValue = 253


_CgsccpGttPref2TblNP_Type.__name__ = "CItpTcNumberingPlan"
_CgsccpGttPref2TblNP_Object = MibTableColumn
cgsccpGttPref2TblNP = _CgsccpGttPref2TblNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 5),
    _CgsccpGttPref2TblNP_Type()
)
cgsccpGttPref2TblNP.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPref2TblNP.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2TblNP.setDescription("Numbering Plan (NP) for the Prefix Conversion Table.")


class _CgsccpGttPref2ItemNAI_Type(CItpTcNAI):
    """Custom type cgsccpGttPref2ItemNAI based on CItpTcNAI"""
    defaultValue = 253


_CgsccpGttPref2ItemNAI_Type.__name__ = "CItpTcNAI"
_CgsccpGttPref2ItemNAI_Object = MibTableColumn
cgsccpGttPref2ItemNAI = _CgsccpGttPref2ItemNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 6),
    _CgsccpGttPref2ItemNAI_Type()
)
cgsccpGttPref2ItemNAI.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPref2ItemNAI.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2ItemNAI.setDescription("Nature of Address Indicator (NAI) for the current item in this Prefix Conversion Table.")


class _CgsccpGttPref2ItemNP_Type(CItpTcNumberingPlan):
    """Custom type cgsccpGttPref2ItemNP based on CItpTcNumberingPlan"""
    defaultValue = 253


_CgsccpGttPref2ItemNP_Type.__name__ = "CItpTcNumberingPlan"
_CgsccpGttPref2ItemNP_Object = MibTableColumn
cgsccpGttPref2ItemNP = _CgsccpGttPref2ItemNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 7),
    _CgsccpGttPref2ItemNP_Type()
)
cgsccpGttPref2ItemNP.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPref2ItemNP.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2ItemNP.setDescription("Numbering Plan (NP) for the current item in this Prefix Conversion Table.")
_CgsccpGttPref2RowStatus_Type = RowStatus
_CgsccpGttPref2RowStatus_Object = MibTableColumn
cgsccpGttPref2RowStatus = _CgsccpGttPref2RowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 8),
    _CgsccpGttPref2RowStatus_Type()
)
cgsccpGttPref2RowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPref2RowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2RowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpGttPref2Table following the RowStatus textual convention.")


class _CgsccpGttPref2EncodingScheme_Type(Integer32):
    """Custom type cgsccpGttPref2EncodingScheme based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("bcdOdd", 1),
          ("bcdEven", 2),
          ("national", 3))
    )


_CgsccpGttPref2EncodingScheme_Type.__name__ = "Integer32"
_CgsccpGttPref2EncodingScheme_Object = MibTableColumn
cgsccpGttPref2EncodingScheme = _CgsccpGttPref2EncodingScheme_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 10, 1, 1, 9),
    _CgsccpGttPref2EncodingScheme_Type()
)
cgsccpGttPref2EncodingScheme.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttPref2EncodingScheme.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttPref2EncodingScheme.setReference("E.164 and E.214 address formats and Q.713")
if mibBuilder.loadTexts:
    cgsccpGttPref2EncodingScheme.setDescription("The encoding scheme to be used for output GTT address as follows. unknown - encoding scheme is not specified at the address level. bcdOdd - Use BCD odd encoding scheme. bcdEven - Use BCD even encoding scheme. national - national specific.")
_CgsccpGttAppGr2_ObjectIdentity = ObjectIdentity
cgsccpGttAppGr2 = _CgsccpGttAppGr2_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11)
)
_CgsccpGttAppGr2Table_Object = MibTable
cgsccpGttAppGr2Table = _CgsccpGttAppGr2Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Table.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Table.setDescription("A table of SCCP GTT Application Group Table entries.")
_CgsccpGttAppGr2TableEntry_Object = MibTableRow
cgsccpGttAppGr2TableEntry = _CgsccpGttAppGr2TableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1)
)
cgsccpGttAppGr2TableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Name"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2EntNum"),
)
if mibBuilder.loadTexts:
    cgsccpGttAppGr2TableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2TableEntry.setDescription("A list of SCCP GTT Application Group attributes.")
_CgsccpGttAppGr2Name_Type = CgsccpGttAppName
_CgsccpGttAppGr2Name_Object = MibTableColumn
cgsccpGttAppGr2Name = _CgsccpGttAppGr2Name_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 1),
    _CgsccpGttAppGr2Name_Type()
)
cgsccpGttAppGr2Name.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Name.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Name.setDescription("The GTT Application Group name.")
_CgsccpGttAppGr2EntNum_Type = Unsigned32
_CgsccpGttAppGr2EntNum_Object = MibTableColumn
cgsccpGttAppGr2EntNum = _CgsccpGttAppGr2EntNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 2),
    _CgsccpGttAppGr2EntNum_Type()
)
cgsccpGttAppGr2EntNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2EntNum.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2EntNum.setDescription("The entry number is an arbitrary number. It is used to identify each application group entry.")
_CgsccpGttAppGr2Mult_Type = CgsccpGttMultInd
_CgsccpGttAppGr2Mult_Object = MibTableColumn
cgsccpGttAppGr2Mult = _CgsccpGttAppGr2Mult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 3),
    _CgsccpGttAppGr2Mult_Type()
)
cgsccpGttAppGr2Mult.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Mult.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Mult.setDescription("The multiplicity of the GTT Application Group.")
_CgsccpGttAppGr2Type_Type = CgsccpGttAppType
_CgsccpGttAppGr2Type_Object = MibTableColumn
cgsccpGttAppGr2Type = _CgsccpGttAppGr2Type_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 4),
    _CgsccpGttAppGr2Type_Type()
)
cgsccpGttAppGr2Type.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Type.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Type.setDescription("The type of the item in the GTT Application Group.")
_CgsccpGttAppGr2Cost_Type = CgsccpGttAppCost
_CgsccpGttAppGr2Cost_Object = MibTableColumn
cgsccpGttAppGr2Cost = _CgsccpGttAppGr2Cost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 5),
    _CgsccpGttAppGr2Cost_Type()
)
cgsccpGttAppGr2Cost.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Cost.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Cost.setDescription("The cost for the item in the GTT Application Group. When the cgsccpGttAppGr2Mult object has 'cost' value, this object is required when entry is created. Otherwise, this value does not apply.")


class _CgsccpGttAppGr2Weight_Type(Unsigned32):
    """Custom type cgsccpGttAppGr2Weight based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 999),
    )


_CgsccpGttAppGr2Weight_Type.__name__ = "Unsigned32"
_CgsccpGttAppGr2Weight_Object = MibTableColumn
cgsccpGttAppGr2Weight = _CgsccpGttAppGr2Weight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 6),
    _CgsccpGttAppGr2Weight_Type()
)
cgsccpGttAppGr2Weight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Weight.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Weight.setDescription("The weighting factor used for the item in the GTT Application Group. When the cgsccpGttAppGr2Mult object has 'cgpa' value, this object is required when entry is created. Otherwise, this value does not apply and can default zero.")


class _CgsccpGttAppGr2Pc_Type(CItpTcPointCode):
    """Custom type cgsccpGttAppGr2Pc based on CItpTcPointCode"""
    defaultValue = 0


_CgsccpGttAppGr2Pc_Type.__name__ = "CItpTcPointCode"
_CgsccpGttAppGr2Pc_Object = MibTableColumn
cgsccpGttAppGr2Pc = _CgsccpGttAppGr2Pc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 7),
    _CgsccpGttAppGr2Pc_Type()
)
cgsccpGttAppGr2Pc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Pc.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Pc.setDescription("The point code specified by the item in the GTT Application Group. When the cgsccpGttAppGr2Type object has 'pc' or pcssn' values this object is required when entry is created. Otherwise, this value does not apply and can default to zero.")


class _CgsccpGttAppGr2Ssn_Type(CItpTcSubSystemNumber):
    """Custom type cgsccpGttAppGr2Ssn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CgsccpGttAppGr2Ssn_Type.__name__ = "CItpTcSubSystemNumber"
_CgsccpGttAppGr2Ssn_Object = MibTableColumn
cgsccpGttAppGr2Ssn = _CgsccpGttAppGr2Ssn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 8),
    _CgsccpGttAppGr2Ssn_Type()
)
cgsccpGttAppGr2Ssn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Ssn.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Ssn.setDescription("The subsystem number (SSN) specified by the item in the GTT Application Group. It is valid only when cgsccpGttAppGr2Type is 'pcssn'. Otherwise it is zero.")
_CgsccpGttAppGr2Ri_Type = CgsccpGttRoutingInd
_CgsccpGttAppGr2Ri_Object = MibTableColumn
cgsccpGttAppGr2Ri = _CgsccpGttAppGr2Ri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 9),
    _CgsccpGttAppGr2Ri_Type()
)
cgsccpGttAppGr2Ri.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Ri.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Ri.setDescription("The routing indicator (RI) specified by the item in the GTT Application Group.")


class _CgsccpGttAppGr2RefCount_Type(Gauge32):
    """Custom type cgsccpGttAppGr2RefCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CgsccpGttAppGr2RefCount_Type.__name__ = "Gauge32"
_CgsccpGttAppGr2RefCount_Object = MibTableColumn
cgsccpGttAppGr2RefCount = _CgsccpGttAppGr2RefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 10),
    _CgsccpGttAppGr2RefCount_Type()
)
cgsccpGttAppGr2RefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2RefCount.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2RefCount.setDescription("The number of global title addresses referring to this application group.")


class _CgsccpGttAppGr2AsName_Type(CItpTcXuaName):
    """Custom type cgsccpGttAppGr2AsName based on CItpTcXuaName"""
    defaultValue = OctetString("")


_CgsccpGttAppGr2AsName_Type.__name__ = "CItpTcXuaName"
_CgsccpGttAppGr2AsName_Object = MibTableColumn
cgsccpGttAppGr2AsName = _CgsccpGttAppGr2AsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 11),
    _CgsccpGttAppGr2AsName_Type()
)
cgsccpGttAppGr2AsName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2AsName.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2AsName.setDescription("The Application Server (AS) name specified by the item in the GTT Application Group. It is valid only when cgsccpGttAppGr2Type is 'as'. Otherwise it is a zero length string.")


class _CgsccpGttAppGr2NewSsn_Type(CItpTcSubSystemNumber):
    """Custom type cgsccpGttAppGr2NewSsn based on CItpTcSubSystemNumber"""
    defaultValue = 0


_CgsccpGttAppGr2NewSsn_Type.__name__ = "CItpTcSubSystemNumber"
_CgsccpGttAppGr2NewSsn_Object = MibTableColumn
cgsccpGttAppGr2NewSsn = _CgsccpGttAppGr2NewSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 12),
    _CgsccpGttAppGr2NewSsn_Type()
)
cgsccpGttAppGr2NewSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2NewSsn.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2NewSsn.setDescription("The new subsystem number (SSN) specified by the item in the GTT Application Group. It is valid only when cgsccpGttAppGr2Type is 'as'. Otherwise it is zero.")
_CgsccpGttAppGr2NumUsed_Type = Counter32
_CgsccpGttAppGr2NumUsed_Object = MibTableColumn
cgsccpGttAppGr2NumUsed = _CgsccpGttAppGr2NumUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 13),
    _CgsccpGttAppGr2NumUsed_Type()
)
cgsccpGttAppGr2NumUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2NumUsed.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2NumUsed.setDescription("The number of times this item in the GTT Application Group is used successfully.")
_CgsccpGttAppGr2Network_Type = CItpTcNetworkName
_CgsccpGttAppGr2Network_Object = MibTableColumn
cgsccpGttAppGr2Network = _CgsccpGttAppGr2Network_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 14),
    _CgsccpGttAppGr2Network_Type()
)
cgsccpGttAppGr2Network.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Network.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2Network.setDescription("The processing of global title translation may result in a packet being transferred from one network to another. This object specifies the target network.")
_CgsccpGttAppGr2RowStatus_Type = RowStatus
_CgsccpGttAppGr2RowStatus_Object = MibTableColumn
cgsccpGttAppGr2RowStatus = _CgsccpGttAppGr2RowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 11, 1, 1, 15),
    _CgsccpGttAppGr2RowStatus_Type()
)
cgsccpGttAppGr2RowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2RowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttAppGr2RowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsccpGttAppGr2Table following the RowStatus textual convention.")
_CgsccpGttErrors_ObjectIdentity = ObjectIdentity
cgsccpGttErrors = _CgsccpGttErrors_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12)
)
_CgsccpGttErrorsTable_Object = MibTable
cgsccpGttErrorsTable = _CgsccpGttErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1)
)
if mibBuilder.loadTexts:
    cgsccpGttErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsTable.setDescription("This table is used to indicate errors in global title translation and will be used to provide information for ciscoGsccpGttErrors notification.")
_CgsccpGttErrorsTableEntry_Object = MibTableRow
cgsccpGttErrorsTableEntry = _CgsccpGttErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1)
)
cgsccpGttErrorsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cgsccpGttErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsTableEntry.setDescription("All objects in this table are derived from other objects in this MIB. At the end of each interval the values of these objects will be updated with number of errors that occurred during last interval. The length of the interval is defined by the cgsccpGttErrorPeriod object.")
_CgsccpGttErrorsSelectorNotFound_Type = Gauge32
_CgsccpGttErrorsSelectorNotFound_Object = MibTableColumn
cgsccpGttErrorsSelectorNotFound = _CgsccpGttErrorsSelectorNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 1),
    _CgsccpGttErrorsSelectorNotFound_Type()
)
cgsccpGttErrorsSelectorNotFound.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSelectorNotFound.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSelectorNotFound.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSelectorNotFound.setDescription("This counter is incremented every time a translation was requested for a combination of Translation Type, Numbering Plan and Nature of Address for which no translation exists in the signalling point. This occurs when no selector is available for the combination of parameters provided in the MSU. This counter is derived from cgsccpInstQ752T7E1 object.")
_CgsccpGttErrorsIncorrectFormat_Type = Gauge32
_CgsccpGttErrorsIncorrectFormat_Object = MibTableColumn
cgsccpGttErrorsIncorrectFormat = _CgsccpGttErrorsIncorrectFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 2),
    _CgsccpGttErrorsIncorrectFormat_Type()
)
cgsccpGttErrorsIncorrectFormat.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsIncorrectFormat.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsIncorrectFormat.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsIncorrectFormat.setDescription("This counter is incremented every time an invalid Global Title format is found while performing the global title translation. This counter is derived from cgsccpInstInvalidGttFormat object.")
_CgsccpGttErrorsGtaNotFound_Type = Gauge32
_CgsccpGttErrorsGtaNotFound_Object = MibTableColumn
cgsccpGttErrorsGtaNotFound = _CgsccpGttErrorsGtaNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 3),
    _CgsccpGttErrorsGtaNotFound_Type()
)
cgsccpGttErrorsGtaNotFound.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsGtaNotFound.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsGtaNotFound.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsGtaNotFound.setDescription("This counter is incremented every time a global title title translations was required and a selector was not found. This counter is derived from cgsccpGttQ752T7E2 object.")
_CgsccpGttErrorsHopViolation_Type = Gauge32
_CgsccpGttErrorsHopViolation_Object = MibTableColumn
cgsccpGttErrorsHopViolation = _CgsccpGttErrorsHopViolation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 4),
    _CgsccpGttErrorsHopViolation_Type()
)
cgsccpGttErrorsHopViolation.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsHopViolation.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsHopViolation.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsHopViolation.setDescription("This counter is incremented every time a hop count violation is found in the MSU. This counter is derived from cgsccpInstQ752T7E13 object.")
_CgsccpGttErrorsMapNotFound_Type = Gauge32
_CgsccpGttErrorsMapNotFound_Object = MibTableColumn
cgsccpGttErrorsMapNotFound = _CgsccpGttErrorsMapNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 5),
    _CgsccpGttErrorsMapNotFound_Type()
)
cgsccpGttErrorsMapNotFound.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsMapNotFound.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsMapNotFound.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsMapNotFound.setDescription("This counter is incremented every time a global title translation is successful to a certain PC/SSN but it was not found in the GTT Mated Application table. This counter is derived from cgsccpInstMapNotFound object.")
_CgsccpGttErrorsUnequipedSS_Type = Gauge32
_CgsccpGttErrorsUnequipedSS_Object = MibTableColumn
cgsccpGttErrorsUnequipedSS = _CgsccpGttErrorsUnequipedSS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 6),
    _CgsccpGttErrorsUnequipedSS_Type()
)
cgsccpGttErrorsUnequipedSS.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsUnequipedSS.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsUnequipedSS.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsUnequipedSS.setDescription("This counter is incremented every time a global title translation could not be performed due to an unequipped subsystem (SS). This counter is derived from cgsccpInstQ752T7E7 object.")
_CgsccpGttErrorsSccpUnavailable_Type = Gauge32
_CgsccpGttErrorsSccpUnavailable_Object = MibTableColumn
cgsccpGttErrorsSccpUnavailable = _CgsccpGttErrorsSccpUnavailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 7),
    _CgsccpGttErrorsSccpUnavailable_Type()
)
cgsccpGttErrorsSccpUnavailable.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSccpUnavailable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSccpUnavailable.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSccpUnavailable.setDescription("This counter is incremented every time a SCCP is unavailable at the GTT Mated Application. This counter is derived from cgsccpGttMapSccpUnavail object.")
_CgsccpGttErrorsDpcUnavailable_Type = Gauge32
_CgsccpGttErrorsDpcUnavailable_Object = MibTableColumn
cgsccpGttErrorsDpcUnavailable = _CgsccpGttErrorsDpcUnavailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 8),
    _CgsccpGttErrorsDpcUnavailable_Type()
)
cgsccpGttErrorsDpcUnavailable.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsDpcUnavailable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsDpcUnavailable.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsDpcUnavailable.setDescription("This counter is incremented every time a point code is unavailable at the GTT Mated Application. This counter is derived from cgsccpGttMapQ752T7E3Un object.")
_CgsccpGttErrorsSsUnavailable_Type = Gauge32
_CgsccpGttErrorsSsUnavailable_Object = MibTableColumn
cgsccpGttErrorsSsUnavailable = _CgsccpGttErrorsSsUnavailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 9),
    _CgsccpGttErrorsSsUnavailable_Type()
)
cgsccpGttErrorsSsUnavailable.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSsUnavailable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSsUnavailable.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSsUnavailable.setDescription("This counter is incremented every time a subsystem is unavailable at the GTT Mated Application. This counter is derived from cgsccpGttMapQ752T7E5 object.")
_CgsccpGttErrorsDpcCongested_Type = Gauge32
_CgsccpGttErrorsDpcCongested_Object = MibTableColumn
cgsccpGttErrorsDpcCongested = _CgsccpGttErrorsDpcCongested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 10),
    _CgsccpGttErrorsDpcCongested_Type()
)
cgsccpGttErrorsDpcCongested.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsDpcCongested.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsDpcCongested.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsDpcCongested.setDescription("This counter is incremented every time a point code is congested at the GTT Mated Application. This counter is derived from cgsccpGttMapQ752T7E4 object.")
_CgsccpGttErrorsSsCongested_Type = Gauge32
_CgsccpGttErrorsSsCongested_Object = MibTableColumn
cgsccpGttErrorsSsCongested = _CgsccpGttErrorsSsCongested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 11),
    _CgsccpGttErrorsSsCongested_Type()
)
cgsccpGttErrorsSsCongested.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSsCongested.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSsCongested.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSsCongested.setDescription("This counter is incremented every time a subsystem is congested at the GTT Mated Application. This counter is derived from cgsccpGttMapQ752T7E6 object.")
_CgsccpGttErrorsRouteFailure_Type = Gauge32
_CgsccpGttErrorsRouteFailure_Object = MibTableColumn
cgsccpGttErrorsRouteFailure = _CgsccpGttErrorsRouteFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 12),
    _CgsccpGttErrorsRouteFailure_Type()
)
cgsccpGttErrorsRouteFailure.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsRouteFailure.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsRouteFailure.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsRouteFailure.setDescription("This counter is incremented every time a the MTP3 layer failed at the GTT Mated Application. This counter is derived from cgsccpGttMapQ752T7E3Fail object.")
_CgsccpGttErrorsSccpUnqualified_Type = Gauge32
_CgsccpGttErrorsSccpUnqualified_Object = MibTableColumn
cgsccpGttErrorsSccpUnqualified = _CgsccpGttErrorsSccpUnqualified_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 13),
    _CgsccpGttErrorsSccpUnqualified_Type()
)
cgsccpGttErrorsSccpUnqualified.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSccpUnqualified.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSccpUnqualified.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSccpUnqualified.setDescription("This counter is incremented every time a global title translation is unsuccessful and the error type not covered by other specific error types. This counter is derived from cgsccpInstQ752Unqualified object.")
_CgsccpGttErrorsReassUnsupported_Type = Gauge32
_CgsccpGttErrorsReassUnsupported_Object = MibTableColumn
cgsccpGttErrorsReassUnsupported = _CgsccpGttErrorsReassUnsupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 14),
    _CgsccpGttErrorsReassUnsupported_Type()
)
cgsccpGttErrorsReassUnsupported.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsReassUnsupported.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsReassUnsupported.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsReassUnsupported.setDescription("This counter is incremented every time when the incoming SCCP message needs to be dropped due to the unsupported reassembly feature. This counter is derived from cgsccpInstReassUnsup object.")
_CgsccpGttErrorsReassFailure_Type = Gauge32
_CgsccpGttErrorsReassFailure_Object = MibTableColumn
cgsccpGttErrorsReassFailure = _CgsccpGttErrorsReassFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 15),
    _CgsccpGttErrorsReassFailure_Type()
)
cgsccpGttErrorsReassFailure.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsReassFailure.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsReassFailure.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsReassFailure.setDescription("This counter is incremented every time when the incoming SCCP message needs to be dropped due to the reassembly failure. This counter is derived from cgsccpInstReassFail object.")
_CgsccpGttErrorsSegUnsupported_Type = Gauge32
_CgsccpGttErrorsSegUnsupported_Object = MibTableColumn
cgsccpGttErrorsSegUnsupported = _CgsccpGttErrorsSegUnsupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 16),
    _CgsccpGttErrorsSegUnsupported_Type()
)
cgsccpGttErrorsSegUnsupported.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSegUnsupported.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSegUnsupported.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSegUnsupported.setDescription("This counter is incremented every time when either SCCP message from a remote node or local SCCP stack needs to be dropped due to the unsupported segmentation feature. This counter is derived from cgsccpInstSegUnsup object.")
_CgsccpGttErrorsSegFailure_Type = Gauge32
_CgsccpGttErrorsSegFailure_Object = MibTableColumn
cgsccpGttErrorsSegFailure = _CgsccpGttErrorsSegFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 12, 1, 1, 17),
    _CgsccpGttErrorsSegFailure_Type()
)
cgsccpGttErrorsSegFailure.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSegFailure.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSegFailure.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpGttErrorsSegFailure.setDescription("This counter is incremented every time when either SCCP message from a remote node or local SCCP stack needs to be dropped due to the segmentation failure. This counter is derived from cgsccpInstSegFail object.")
_CgsccpSSN_ObjectIdentity = ObjectIdentity
cgsccpSSN = _CgsccpSSN_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 13)
)
_CgsccpSSNTable_Object = MibTable
cgsccpSSNTable = _CgsccpSSNTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 13, 1)
)
if mibBuilder.loadTexts:
    cgsccpSSNTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNTable.setDescription("The SSN table provides a breakdown of SCCP measurements at local subsystem level.")
_CgsccpSSNEntry_Object = MibTableRow
cgsccpSSNEntry = _CgsccpSSNEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 13, 1, 1)
)
cgsccpSSNEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpSsn"),
)
if mibBuilder.loadTexts:
    cgsccpSSNEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNEntry.setDescription("Each table entry represents a specific local subsystem number(SSN).")
_CgsccpSsn_Type = CItpTcSubSystemNumber
_CgsccpSsn_Object = MibTableColumn
cgsccpSsn = _CgsccpSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 13, 1, 1, 1),
    _CgsccpSsn_Type()
)
cgsccpSsn.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpSsn.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSsn.setDescription("The SCCP subsystem number.")
_CgsccpSSNNumProhibits_Type = Counter32
_CgsccpSSNNumProhibits_Object = MibTableColumn
cgsccpSSNNumProhibits = _CgsccpSSNNumProhibits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 13, 1, 1, 2),
    _CgsccpSSNNumProhibits_Type()
)
cgsccpSSNNumProhibits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpSSNNumProhibits.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNNumProhibits.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgsccpSSNNumProhibits.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 8.")
if mibBuilder.loadTexts:
    cgsccpSSNNumProhibits.setDescription("This counter is incremented every time this local subsystem transitions to prohibit state at this instance (Q752/8.9).")
_CgsccpSSNNumAllows_Type = Counter32
_CgsccpSSNNumAllows_Object = MibTableColumn
cgsccpSSNNumAllows = _CgsccpSSNNumAllows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 13, 1, 1, 3),
    _CgsccpSSNNumAllows_Type()
)
cgsccpSSNNumAllows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpSSNNumAllows.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNNumAllows.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgsccpSSNNumAllows.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 8.")
if mibBuilder.loadTexts:
    cgsccpSSNNumAllows.setDescription("This counter is incremented every time this local subsystem transitions to allowed state at this instance (Q752/8.10).")
_CgsccpClassSsn_ObjectIdentity = ObjectIdentity
cgsccpClassSsn = _CgsccpClassSsn_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14)
)
_CgsccpSSNClassTable_Object = MibTable
cgsccpSSNClassTable = _CgsccpSSNClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1)
)
if mibBuilder.loadTexts:
    cgsccpSSNClassTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNClassTable.setDescription("The SSN Class table contains information about the number of UDT, XUDT, LUDT messages originated and terminated for a specific SSN and class. This provides the granularity of information required by Q752 elements 9.6 and 9.7")
_CgsccpSSNClassEntry_Object = MibTableRow
cgsccpSSNClassEntry = _CgsccpSSNClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1, 1)
)
cgsccpSSNClassEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpSsn"),
    (0, "CISCO-ITP-GSCCP-MIB", "cgsccpClassIdx"),
)
if mibBuilder.loadTexts:
    cgsccpSSNClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNClassEntry.setDescription("Each table entry represents a specific class and subsystem number(SSN).")
_CgsccpClassIdx_Type = CgsccpClass
_CgsccpClassIdx_Object = MibTableColumn
cgsccpClassIdx = _CgsccpClassIdx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1, 1, 1),
    _CgsccpClassIdx_Type()
)
cgsccpClassIdx.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsccpClassIdx.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpClassIdx.setDescription("The SCCP Class index.")
_CgsccpSSNClassUDTMsgsSent_Type = Counter32
_CgsccpSSNClassUDTMsgsSent_Object = MibTableColumn
cgsccpSSNClassUDTMsgsSent = _CgsccpSSNClassUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1, 1, 2),
    _CgsccpSSNClassUDTMsgsSent_Type()
)
cgsccpSSNClassUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpSSNClassUDTMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNClassUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpSSNClassUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpSSNClassUDTMsgsSent.setDescription("This counter is incremented every time a unitdata (UDT) message is sent for this SCCP class and SSN(Q752/9.6).")
_CgsccpSSNClassUDTMsgsRcvd_Type = Counter32
_CgsccpSSNClassUDTMsgsRcvd_Object = MibTableColumn
cgsccpSSNClassUDTMsgsRcvd = _CgsccpSSNClassUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1, 1, 3),
    _CgsccpSSNClassUDTMsgsRcvd_Type()
)
cgsccpSSNClassUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpSSNClassUDTMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNClassUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpSSNClassUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpSSNClassUDTMsgsRcvd.setDescription("This counter is incremented every time a unitdata (UDT) message is received for this SCCP class and SSN(Q752/9.7).")
_CgsccpSSNClassXUDTMsgsSent_Type = Counter32
_CgsccpSSNClassXUDTMsgsSent_Object = MibTableColumn
cgsccpSSNClassXUDTMsgsSent = _CgsccpSSNClassXUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1, 1, 4),
    _CgsccpSSNClassXUDTMsgsSent_Type()
)
cgsccpSSNClassXUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpSSNClassXUDTMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNClassXUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpSSNClassXUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpSSNClassXUDTMsgsSent.setDescription("This counter is incremented every time an extended unitdata (XUDT) message is sent for this SCCP class and SSN (Q752/9.6).")
_CgsccpSSNClassXUDTMsgsRcvd_Type = Counter32
_CgsccpSSNClassXUDTMsgsRcvd_Object = MibTableColumn
cgsccpSSNClassXUDTMsgsRcvd = _CgsccpSSNClassXUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1, 1, 5),
    _CgsccpSSNClassXUDTMsgsRcvd_Type()
)
cgsccpSSNClassXUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpSSNClassXUDTMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNClassXUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpSSNClassXUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpSSNClassXUDTMsgsRcvd.setDescription("This counter is incremented every time an extended unitdata (XUDT) message is received for this SCCP class and SSN (Q752/9.7).")
_CgsccpSSNClassLUDTMsgsSent_Type = Counter32
_CgsccpSSNClassLUDTMsgsSent_Object = MibTableColumn
cgsccpSSNClassLUDTMsgsSent = _CgsccpSSNClassLUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1, 1, 6),
    _CgsccpSSNClassLUDTMsgsSent_Type()
)
cgsccpSSNClassLUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpSSNClassLUDTMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNClassLUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpSSNClassLUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpSSNClassLUDTMsgsSent.setDescription("This counter is incremented every time a long unitdata (LUDT) message is sent for this SCCP class and SSN (Q752/9.6).")
_CgsccpSSNClassLUDTMsgsRcvd_Type = Counter32
_CgsccpSSNClassLUDTMsgsRcvd_Object = MibTableColumn
cgsccpSSNClassLUDTMsgsRcvd = _CgsccpSSNClassLUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 14, 1, 1, 7),
    _CgsccpSSNClassLUDTMsgsRcvd_Type()
)
cgsccpSSNClassLUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsccpSSNClassLUDTMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpSSNClassLUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cgsccpSSNClassLUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cgsccpSSNClassLUDTMsgsRcvd.setDescription("This counter is incremented every time a long unitdata (LUDT) message is received for this SCCP class and SSN (Q752/9.7).")
_CgsccpNotificationsInfo_ObjectIdentity = ObjectIdentity
cgsccpNotificationsInfo = _CgsccpNotificationsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 15)
)
_CgsccpLocalDisplaySS_Type = Unsigned32
_CgsccpLocalDisplaySS_Object = MibScalar
cgsccpLocalDisplaySS = _CgsccpLocalDisplaySS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 15, 1),
    _CgsccpLocalDisplaySS_Type()
)
cgsccpLocalDisplaySS.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpLocalDisplaySS.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpLocalDisplaySS.setUnits("seconds")
if mibBuilder.loadTexts:
    cgsccpLocalDisplaySS.setDescription("Local subsystem in display format.")
_CgsccpLocalSsStatus_Type = CgsccpGttMapSsStatus
_CgsccpLocalSsStatus_Object = MibScalar
cgsccpLocalSsStatus = _CgsccpLocalSsStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 1, 15, 2),
    _CgsccpLocalSsStatus_Type()
)
cgsccpLocalSsStatus.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsccpLocalSsStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsccpLocalSsStatus.setDescription("Local subsystem status.")
_CiscoGsccpMIBConform_ObjectIdentity = ObjectIdentity
ciscoGsccpMIBConform = _CiscoGsccpMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2)
)
_CiscoGsccpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGsccpMIBCompliances = _CiscoGsccpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1)
)
_CiscoGsccpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGsccpMIBGroups = _CiscoGsccpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2)
)

# Managed Objects groups

ciscoGsccpGlobalEntryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 1)
)
ciscoGsccpGlobalEntryGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslateSample"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslatePeriod"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslateRate"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapStateNotifEnabled"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttLoadTableNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGlobalEntryGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGsccpGlobalEntryGroup.setDescription("Gateway SCCP Scalar objects.")

ciscoGsccpInstTableEntryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 2)
)
ciscoGsccpInstTableEntryGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpInstTotalMsgs"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLocalMsgs"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstTotalGttMsgs"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTSMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTSMsgsAttempted"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTSMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTSMsgsAttempted"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTSMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTSMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLUDTSMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLUDTMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLUDTSMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstCrToMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstCrefToMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstCrFromMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstCrefFromMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstRsrToMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstRsrFromMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstErrToMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstErrFromMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstQ752T7E1"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstInvalidGttFormat"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstQ752T7E13"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstMapNotFound"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstQ752T7E7"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstGttConfigStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstConfigTS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstGttConfigTS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLastURL"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstConPcTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstMapTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstGtaTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstSelTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstAppGrTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpInstTableEntryGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGsccpInstTableEntryGroup.setDescription("SCCP main objects.")

ciscoGsccpGttConPcGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 3)
)
ciscoGsccpGttConPcGroup.setObjects(
    ("CISCO-ITP-GSCCP-MIB", "cgsccpGttConPcRowStatus")
)
if mibBuilder.loadTexts:
    ciscoGsccpGttConPcGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttConPcGroup.setDescription("SCCP Concerned Point Code objects.")

ciscoGsccpGttAppGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 4)
)
ciscoGsccpGttAppGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrType"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrPc"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrSsn"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrRi"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrMult"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrRefCount"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrAsName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrNewSsn"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrNumUsed"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttAppGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGsccpGttAppGroup.setDescription("SCCP GTT Application Group objects.")

ciscoGsccpGttMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 5)
)
ciscoGsccpGttMapGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapDisplayPC"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapDisplaySS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapType"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapPcStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapSsStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapMultInd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapBackupPc"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapBackupSsn"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapConPcList"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapReRouteOnCong"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapAdjacent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapLastSsUsed"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapUsed"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapAltUsed"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapSccpUnavail"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapQ752T7E3Fail"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapQ752T7E3Un"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapQ752T7E4"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapQ752T7E5"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapQ752T7E6"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapRefCount"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapCongStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttMapGroup.setDescription("SCCP GTT Mated Application objects.")

ciscoGsccpGttSelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 6)
)
ciscoGsccpGttSelGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttSelName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttSelNumPerf"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttQ752T7E2"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttSelQOS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttSelRefCount"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttSelPrePrefConv"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttSelPostPrefConv"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttSelRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttSelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttSelGroup.setDescription("SCCP GTT Selector objects.")

ciscoGsccpGttGtaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 7)
)
ciscoGsccpGttGtaGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaSelName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaResType"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaResPc"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaResMap"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaResAppGroup"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaTTorSSN"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaTTorSSNvalue"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaRoutingInd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaQOS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaAddrDisp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaAddrLen"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaAsName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttGtaGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGsccpGttGtaGroup.setDescription("SCCP GTT Global Title Address objects.")

ciscoGsccpGttPrefGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 8)
)
ciscoGsccpGttPrefGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttPrefOutAddr"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPrefTblNAI"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPrefTblNP"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPrefItemNAI"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPrefItemNP"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPrefRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttPrefGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGsccpGttPrefGroup.setDescription("SCCP GTT Prefix Conversion Table objects.")

ciscoGsccpGttPrefGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 10)
)
ciscoGsccpGttPrefGroupRev1.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2OutAddr"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2TblNAI"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2TblNP"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2ItemNAI"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2ItemNP"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2RowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttPrefGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttPrefGroupRev1.setDescription("SCCP GTT Prefix Conversion Table objects.")

ciscoGsccpInstTableEntryGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 11)
)
ciscoGsccpInstTableEntryGroupRev1.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpInstTotalMsgs"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLocalMsgs"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstTotalGttMsgs"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTSMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTSMsgsAttempted"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstUDTSMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTSMsgsAttempted"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTSMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstXUDTSMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLUDTSMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLUDTMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLUDTSMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstCrToMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstCrefToMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstCrFromMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstCrefFromMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstRsrToMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstRsrFromMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstErrToMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstErrFromMtp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstQ752T7E1"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstInvalidGttFormat"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstQ752T7E13"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstMapNotFound"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstQ752T7E7"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstGttConfigStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstConfigTS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstGttConfigTS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLastURL"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstConPcTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstMapTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstGtaTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstSelTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstAppGrTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstRowStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstPrefTableEntries"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstQ752Unqualified"))
)
if mibBuilder.loadTexts:
    ciscoGsccpInstTableEntryGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpInstTableEntryGroupRev1.setDescription("SCCP main objects.")

ciscoGsccpGlobalEntryGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 12)
)
ciscoGsccpGlobalEntryGroupRev1.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslateSample"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslatePeriod"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslateRate"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapStateNotifEnabled"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttLoadTableNotifEnabled"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslateTS"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGlobalEntryGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGlobalEntryGroupRev1.setDescription("Gateway SCCP Scalar objects.")

ciscoGsccpGttAppGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 13)
)
ciscoGsccpGttAppGroupRev2.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrType"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrPc"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrSsn"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrRi"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrMult"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrRefCount"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrAsName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrNewSsn"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrNumUsed"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrRowStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGrNetwork"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttAppGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGsccpGttAppGroupRev2.setDescription("SCCP GTT Application Group objects.")

ciscoGsccpGttGtaGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 14)
)
ciscoGsccpGttGtaGroupRev2.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaSelName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaResType"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaResPc"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaResMap"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaResAppGroup"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaTTorSSN"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaTTorSSNvalue"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaRoutingInd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaQOS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaAddrDisp"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaAddrLen"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaAsName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaRowStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttGtaNetwork"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttGtaGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttGtaGroupRev2.setDescription("SCCP GTT Global Title Address objects.")

ciscoGsccpGttAppGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 15)
)
ciscoGsccpGttAppGroupRev3.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Mult"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Type"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Cost"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Weight"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Pc"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Ssn"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Ri"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2RefCount"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2AsName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2NewSsn"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2NumUsed"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2Network"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttAppGr2RowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttAppGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttAppGroupRev3.setDescription("SCCP GTT Application Group objects.")

ciscoGsccpGttErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 17)
)
ciscoGsccpGttErrorsGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorPeriod"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorRecoveryCount"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstErrorIndicator"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttTransErrorsNotifEnabled"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSelectorNotFound"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsIncorrectFormat"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsGtaNotFound"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsHopViolation"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsMapNotFound"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsUnequipedSS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSccpUnavailable"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsDpcUnavailable"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSsUnavailable"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsDpcCongested"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSsCongested"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsRouteFailure"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSccpUnqualified"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttErrorsGroup.setDescription("SCCP GTT Application Group objects.")

ciscoGsccpGttPrefGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 18)
)
ciscoGsccpGttPrefGroupSup1.setObjects(
    ("CISCO-ITP-GSCCP-MIB", "cgsccpGttPref2EncodingScheme")
)
if mibBuilder.loadTexts:
    ciscoGsccpGttPrefGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttPrefGroupSup1.setDescription("SCCP GTT additional prefix conversion objects.")

ciscoGsccpGlobalEntryGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 19)
)
ciscoGsccpGlobalEntryGroupSup1.setObjects(
    ("CISCO-ITP-GSCCP-MIB", "cgsccpGttTranslatePhysicalIndex")
)
if mibBuilder.loadTexts:
    ciscoGsccpGlobalEntryGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGlobalEntryGroupSup1.setDescription("SCCP translation physical index.")

ciscoGsccpInstTableEntryGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 20)
)
ciscoGsccpInstTableEntryGroupSup1.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpInstReassUnsup"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstReassFail"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstSegUnsup"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstSegFail"))
)
if mibBuilder.loadTexts:
    ciscoGsccpInstTableEntryGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpInstTableEntryGroupSup1.setDescription("SCCP Instance table additional objects.")

ciscoGsccpGttMapGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 21)
)
ciscoGsccpGttMapGroupSup1.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapCongLvl1"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapCongLvl2"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapCongLvl3"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapSSPRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapSSARcvd"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttMapGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttMapGroupSup1.setDescription("SCCP GTT Mated Application additional objects.")

ciscoGsccpGttErrorsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 22)
)
ciscoGsccpGttErrorsGroupSup1.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsReassUnsupported"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsReassFailure"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSegUnsupported"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSegFailure"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttErrorsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttErrorsGroupSup1.setDescription("SCCP GTT additional error objects.")

ciscoGsccpGttSsnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 23)
)
ciscoGsccpGttSsnGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpSSNNumProhibits"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpSSNNumAllows"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttSsnGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttSsnGroup.setDescription("SCCP SSN measurement objects.")

ciscoGsccpGttSsnClassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 24)
)
ciscoGsccpGttSsnClassGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpSSNClassUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpSSNClassUDTMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpSSNClassXUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpSSNClassXUDTMsgsRcvd"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpSSNClassLUDTMsgsSent"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpSSNClassLUDTMsgsRcvd"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttSsnClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttSsnClassGroup.setDescription("SCCP SSN Class measurement objects.")

ciscoGsccpNotificationsInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 25)
)
ciscoGsccpNotificationsInfoGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpLocalDisplaySS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpLocalSsStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpNotificationsInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpNotificationsInfoGroup.setDescription("SCCP notification information objects.")

ciscoGsccpGttSelGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 27)
)
ciscoGsccpGttSelGroupSup1.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "cgsccpGttNextSelName"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttNextSelRefed"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttSelGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsccpGttSelGroupSup1.setDescription("SCCP GTT selector table additional objects.")


# Notification objects

ciscoGsccpGttMapStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 0, 1)
)
ciscoGsccpGttMapStateChange.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapDisplayPC"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapDisplaySS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapSsStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttMapStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpGttMapStateChange.setDescription("The notification generated when a mated application subsystem changes to a new state. The value of cgsccpGttMapSsStatus indicates the new state for the subsystem.")

ciscoGsccpGttLoadTable = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 0, 2)
)
ciscoGsccpGttLoadTable.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstGttConfigStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstLastURL"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttLoadTable.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpGttLoadTable.setDescription("This notification is generated whenever a load operation is started or completes.")

ciscoGsccpGttErrors = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 0, 3)
)
ciscoGsccpGttErrors.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstErrorIndicator"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSelectorNotFound"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsIncorrectFormat"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsGtaNotFound"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsHopViolation"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsMapNotFound"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsUnequipedSS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSccpUnavailable"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsDpcUnavailable"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSsUnavailable"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsDpcCongested"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSsCongested"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsRouteFailure"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSccpUnqualified"))
)
if mibBuilder.loadTexts:
    ciscoGsccpGttErrors.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpGttErrors.setDescription("This notification is generated whenever any global title error is encountered in last interval specified by the cgsccpGttErrorPeriod and the cgsccpInstErrorIndicator will be set to true. The notification will also be generated when errors have abated. The notification is generated after the number of recovery intervals as specified by the cgsccpGttErrorRecoveryCount object has passed without any global title errors.")

ciscoGsccpSegReassUnsup = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 0, 4)
)
ciscoGsccpSegReassUnsup.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpInstErrorIndicator"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsReassUnsupported"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsReassFailure"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSegUnsupported"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttErrorsSegFailure"))
)
if mibBuilder.loadTexts:
    ciscoGsccpSegReassUnsup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpSegReassUnsup.setDescription("This notification is generated initially when a SCCP message is dropped due to a segmentation or reassembly unsupported or failure errors in last interval specified by the cgsccpGttErrorPeriod and the cgsccpInstErrorIndicator will be set to true. The notification will also be generated after the number of recovery intervals as specified by the cgsccpGttErrorRecoveryCount object has passed without any segmentation or reassembly unsupported errors.")

ciscoGsccpSOGReceived = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 0, 5)
)
ciscoGsccpSOGReceived.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapDisplayPC"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapDisplaySS"))
)
if mibBuilder.loadTexts:
    ciscoGsccpSOGReceived.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpSOGReceived.setDescription("This notification is generated initially when a Subsystem Out-of-Service Grant is sent in response to a Subsystem Out-of-Service Request message. The affected PC and affected SSN are provided with this notification.")

ciscoGsccpRmtCongestion = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 0, 6)
)
ciscoGsccpRmtCongestion.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapDisplayPC"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapCongStatus"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapCongLvl1"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapCongLvl2"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpGttMapCongLvl3"))
)
if mibBuilder.loadTexts:
    ciscoGsccpRmtCongestion.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpRmtCongestion.setDescription("This notification is generated initially when congestion is experienced in the remote SCCP component for the first time in last interval specified by the cgsccpGttErrorPeriod. The notification is generated after the number of recovery intervals as specified by the cgsccpGttErrorRecoveryCount object has passed without any congestion errors and total number of local congestion observed for different congestion levels at the end of the interval along with the latest known congestion status for that remote signalling point will be provided.")

ciscoGsccpLocalSsStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 0, 7)
)
ciscoGsccpLocalSsStateChange.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpLocalDisplaySS"),
        ("CISCO-ITP-GSCCP-MIB", "cgsccpLocalSsStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsccpLocalSsStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpLocalSsStateChange.setDescription("The notification generated when a local application subsystem changes to a new state. The subsystem number and the latest subsystem state will be provided in this notification.")


# Notifications groups

ciscoGsccpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 9)
)
ciscoGsccpNotificationsGroup.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapStateChange"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttLoadTable"))
)
if mibBuilder.loadTexts:
    ciscoGsccpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpNotificationsGroup.setDescription("SCCP notification objects.")

ciscoGsccpNotificationsGroupSup1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 16)
)
ciscoGsccpNotificationsGroupSup1.setObjects(
    ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttErrors")
)
if mibBuilder.loadTexts:
    ciscoGsccpNotificationsGroupSup1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpNotificationsGroupSup1.setDescription("SCCP Error notification objects.")

ciscoGsccpNotificationsGroupSup2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 2, 26)
)
ciscoGsccpNotificationsGroupSup2.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpSegReassUnsup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpSOGReceived"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpRmtCongestion"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpLocalSsStateChange"))
)
if mibBuilder.loadTexts:
    ciscoGsccpNotificationsGroupSup2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpNotificationsGroupSup2.setDescription("SCCP additional notification objects.")


# Agent capabilities


# Module compliance

ciscoGsccpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1, 1)
)
ciscoGsccpMIBCompliance.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttConPcGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttAppGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttGtaGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoGsccpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSCCP-MIB.my MIB")

ciscoGsccpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1, 2)
)
ciscoGsccpMIBComplianceRev1.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttConPcGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttAppGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttGtaGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSCCP-MIB.my MIB")

ciscoGsccpMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1, 3)
)
ciscoGsccpMIBComplianceRev2.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttConPcGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttAppGroupRev2"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttGtaGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSCCP-MIB.my MIB")

ciscoGsccpMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1, 4)
)
ciscoGsccpMIBComplianceRev3.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttConPcGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttGtaGroupRev2"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttAppGroupRev3"))
)
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev3.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSCCP-MIB.my MIB")

ciscoGsccpMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1, 5)
)
ciscoGsccpMIBComplianceRev4.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttConPcGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttGtaGroupRev2"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttAppGroupRev3"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttErrorsGroup"))
)
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev4.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSCCP-MIB.my MIB")

ciscoGsccpMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1, 6)
)
ciscoGsccpMIBComplianceRev5.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttConPcGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttGtaGroupRev2"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttAppGroupRev3"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttErrorsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev5.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSCCP-MIB.my MIB")

ciscoGsccpMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1, 7)
)
ciscoGsccpMIBComplianceRev6.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttConPcGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttGtaGroupRev2"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttAppGroupRev3"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttErrorsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttErrorsGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSsnGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSsnClassGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsInfoGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroupSup2"))
)
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev6.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSCCP-MIB.my MIB")

ciscoGsccpMIBComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 335, 2, 1, 8)
)
ciscoGsccpMIBComplianceRev7.setObjects(
      *(("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttConPcGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupRev1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttGtaGroupRev2"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttAppGroupRev3"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttErrorsGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttPrefGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGlobalEntryGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpInstTableEntryGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttMapGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttErrorsGroupSup1"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSsnGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSsnClassGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsInfoGroup"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpNotificationsGroupSup2"),
        ("CISCO-ITP-GSCCP-MIB", "ciscoGsccpGttSelGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev7.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsccpMIBComplianceRev7.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSCCP-MIB.my MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-GSCCP-MIB",
    **{"CgsccpConPcListName": CgsccpConPcListName,
       "CgsccpGttSelName": CgsccpGttSelName,
       "CgsccpGttAppName": CgsccpGttAppName,
       "CgsccpGttPrefName": CgsccpGttPrefName,
       "CgsccpGttDisplaySS": CgsccpGttDisplaySS,
       "CgsccpGttAppCost": CgsccpGttAppCost,
       "CgsccpGttAppType": CgsccpGttAppType,
       "CgsccpGttMapType": CgsccpGttMapType,
       "CgsccpGttGtaResType": CgsccpGttGtaResType,
       "CgsccpGttRoutingInd": CgsccpGttRoutingInd,
       "CgsccpGttMapPcStatus": CgsccpGttMapPcStatus,
       "CgsccpGttMapSsStatus": CgsccpGttMapSsStatus,
       "CgsccpGttMultInd": CgsccpGttMultInd,
       "CgsccpGttMapCongStatus": CgsccpGttMapCongStatus,
       "CgsccpGttTransType": CgsccpGttTransType,
       "CgsccpGttQOS": CgsccpGttQOS,
       "CgsccpGttGlobalTitleInd": CgsccpGttGlobalTitleInd,
       "CgsccpClass": CgsccpClass,
       "ciscoGsccpMIB": ciscoGsccpMIB,
       "ciscoGsccpMIBNotifs": ciscoGsccpMIBNotifs,
       "ciscoGsccpGttMapStateChange": ciscoGsccpGttMapStateChange,
       "ciscoGsccpGttLoadTable": ciscoGsccpGttLoadTable,
       "ciscoGsccpGttErrors": ciscoGsccpGttErrors,
       "ciscoGsccpSegReassUnsup": ciscoGsccpSegReassUnsup,
       "ciscoGsccpSOGReceived": ciscoGsccpSOGReceived,
       "ciscoGsccpRmtCongestion": ciscoGsccpRmtCongestion,
       "ciscoGsccpLocalSsStateChange": ciscoGsccpLocalSsStateChange,
       "ciscoGsccpMIBObjects": ciscoGsccpMIBObjects,
       "cgsccpScalars": cgsccpScalars,
       "cgsccpGttTranslateSample": cgsccpGttTranslateSample,
       "cgsccpGttTranslatePeriod": cgsccpGttTranslatePeriod,
       "cgsccpGttMapStateNotifEnabled": cgsccpGttMapStateNotifEnabled,
       "cgsccpGttLoadTableNotifEnabled": cgsccpGttLoadTableNotifEnabled,
       "cgsccpGttTransErrorsNotifEnabled": cgsccpGttTransErrorsNotifEnabled,
       "cgsccpGttErrorPeriod": cgsccpGttErrorPeriod,
       "cgsccpGttErrorRecoveryCount": cgsccpGttErrorRecoveryCount,
       "cgsccpInst": cgsccpInst,
       "cgsccpInstTable": cgsccpInstTable,
       "cgsccpInstTableEntry": cgsccpInstTableEntry,
       "cgsccpInstTotalMsgs": cgsccpInstTotalMsgs,
       "cgsccpInstLocalMsgs": cgsccpInstLocalMsgs,
       "cgsccpInstTotalGttMsgs": cgsccpInstTotalGttMsgs,
       "cgsccpInstUDTMsgsSent": cgsccpInstUDTMsgsSent,
       "cgsccpInstUDTSMsgsSent": cgsccpInstUDTSMsgsSent,
       "cgsccpInstUDTSMsgsAttempted": cgsccpInstUDTSMsgsAttempted,
       "cgsccpInstUDTMsgsRcvd": cgsccpInstUDTMsgsRcvd,
       "cgsccpInstUDTSMsgsRcvd": cgsccpInstUDTSMsgsRcvd,
       "cgsccpInstXUDTMsgsSent": cgsccpInstXUDTMsgsSent,
       "cgsccpInstXUDTSMsgsAttempted": cgsccpInstXUDTSMsgsAttempted,
       "cgsccpInstXUDTSMsgsSent": cgsccpInstXUDTSMsgsSent,
       "cgsccpInstXUDTMsgsRcvd": cgsccpInstXUDTMsgsRcvd,
       "cgsccpInstXUDTSMsgsRcvd": cgsccpInstXUDTSMsgsRcvd,
       "cgsccpInstLUDTMsgsSent": cgsccpInstLUDTMsgsSent,
       "cgsccpInstLUDTSMsgsSent": cgsccpInstLUDTSMsgsSent,
       "cgsccpInstLUDTMsgsRcvd": cgsccpInstLUDTMsgsRcvd,
       "cgsccpInstLUDTSMsgsRcvd": cgsccpInstLUDTSMsgsRcvd,
       "cgsccpInstCrToMtp": cgsccpInstCrToMtp,
       "cgsccpInstCrefToMtp": cgsccpInstCrefToMtp,
       "cgsccpInstCrFromMtp": cgsccpInstCrFromMtp,
       "cgsccpInstCrefFromMtp": cgsccpInstCrefFromMtp,
       "cgsccpInstRsrToMtp": cgsccpInstRsrToMtp,
       "cgsccpInstRsrFromMtp": cgsccpInstRsrFromMtp,
       "cgsccpInstErrToMtp": cgsccpInstErrToMtp,
       "cgsccpInstErrFromMtp": cgsccpInstErrFromMtp,
       "cgsccpInstQ752T7E1": cgsccpInstQ752T7E1,
       "cgsccpInstInvalidGttFormat": cgsccpInstInvalidGttFormat,
       "cgsccpInstQ752T7E13": cgsccpInstQ752T7E13,
       "cgsccpInstMapNotFound": cgsccpInstMapNotFound,
       "cgsccpInstQ752T7E7": cgsccpInstQ752T7E7,
       "cgsccpInstGttConfigStatus": cgsccpInstGttConfigStatus,
       "cgsccpInstConfigTS": cgsccpInstConfigTS,
       "cgsccpInstGttConfigTS": cgsccpInstGttConfigTS,
       "cgsccpInstLastURL": cgsccpInstLastURL,
       "cgsccpInstConPcTableEntries": cgsccpInstConPcTableEntries,
       "cgsccpInstMapTableEntries": cgsccpInstMapTableEntries,
       "cgsccpInstGtaTableEntries": cgsccpInstGtaTableEntries,
       "cgsccpInstSelTableEntries": cgsccpInstSelTableEntries,
       "cgsccpInstAppGrTableEntries": cgsccpInstAppGrTableEntries,
       "cgsccpInstRowStatus": cgsccpInstRowStatus,
       "cgsccpInstPrefTableEntries": cgsccpInstPrefTableEntries,
       "cgsccpInstQ752Unqualified": cgsccpInstQ752Unqualified,
       "cgsccpInstErrorIndicator": cgsccpInstErrorIndicator,
       "cgsccpInstReassUnsup": cgsccpInstReassUnsup,
       "cgsccpInstReassFail": cgsccpInstReassFail,
       "cgsccpInstSegUnsup": cgsccpInstSegUnsup,
       "cgsccpInstSegFail": cgsccpInstSegFail,
       "cgsccpGttConPc": cgsccpGttConPc,
       "cgsccpGttConPcTable": cgsccpGttConPcTable,
       "cgsccpGttConPcTableEntry": cgsccpGttConPcTableEntry,
       "cgsccpGttConPcListName": cgsccpGttConPcListName,
       "cgsccpGttConPointCode": cgsccpGttConPointCode,
       "cgsccpGttConPcRowStatus": cgsccpGttConPcRowStatus,
       "cgsccpGttMap": cgsccpGttMap,
       "cgsccpGttMapTable": cgsccpGttMapTable,
       "cgsccpGttMapTableEntry": cgsccpGttMapTableEntry,
       "cgsccpGttMapPc": cgsccpGttMapPc,
       "cgsccpGttMapSsn": cgsccpGttMapSsn,
       "cgsccpGttMapDisplayPC": cgsccpGttMapDisplayPC,
       "cgsccpGttMapDisplaySS": cgsccpGttMapDisplaySS,
       "cgsccpGttMapType": cgsccpGttMapType,
       "cgsccpGttMapPcStatus": cgsccpGttMapPcStatus,
       "cgsccpGttMapSsStatus": cgsccpGttMapSsStatus,
       "cgsccpGttMapMultInd": cgsccpGttMapMultInd,
       "cgsccpGttMapBackupPc": cgsccpGttMapBackupPc,
       "cgsccpGttMapBackupSsn": cgsccpGttMapBackupSsn,
       "cgsccpGttMapConPcList": cgsccpGttMapConPcList,
       "cgsccpGttMapReRouteOnCong": cgsccpGttMapReRouteOnCong,
       "cgsccpGttMapAdjacent": cgsccpGttMapAdjacent,
       "cgsccpGttMapLastSsUsed": cgsccpGttMapLastSsUsed,
       "cgsccpGttMapUsed": cgsccpGttMapUsed,
       "cgsccpGttMapAltUsed": cgsccpGttMapAltUsed,
       "cgsccpGttMapSccpUnavail": cgsccpGttMapSccpUnavail,
       "cgsccpGttMapQ752T7E3Fail": cgsccpGttMapQ752T7E3Fail,
       "cgsccpGttMapQ752T7E3Un": cgsccpGttMapQ752T7E3Un,
       "cgsccpGttMapQ752T7E4": cgsccpGttMapQ752T7E4,
       "cgsccpGttMapQ752T7E5": cgsccpGttMapQ752T7E5,
       "cgsccpGttMapQ752T7E6": cgsccpGttMapQ752T7E6,
       "cgsccpGttMapRefCount": cgsccpGttMapRefCount,
       "cgsccpGttMapCongStatus": cgsccpGttMapCongStatus,
       "cgsccpGttMapRowStatus": cgsccpGttMapRowStatus,
       "cgsccpGttMapCongLvl1": cgsccpGttMapCongLvl1,
       "cgsccpGttMapCongLvl2": cgsccpGttMapCongLvl2,
       "cgsccpGttMapCongLvl3": cgsccpGttMapCongLvl3,
       "cgsccpGttMapSSPRcvd": cgsccpGttMapSSPRcvd,
       "cgsccpGttMapSSARcvd": cgsccpGttMapSSARcvd,
       "cgsccpGttSel": cgsccpGttSel,
       "cgsccpGttSelTable": cgsccpGttSelTable,
       "cgsccpGttSelTableEntry": cgsccpGttSelTableEntry,
       "cgsccpGttSelTT": cgsccpGttSelTT,
       "cgsccpGttSelNAI": cgsccpGttSelNAI,
       "cgsccpGttSelNP": cgsccpGttSelNP,
       "cgsccpGttSelGTI": cgsccpGttSelGTI,
       "cgsccpGttSelName": cgsccpGttSelName,
       "cgsccpGttSelNumPerf": cgsccpGttSelNumPerf,
       "cgsccpGttQ752T7E2": cgsccpGttQ752T7E2,
       "cgsccpGttSelQOS": cgsccpGttSelQOS,
       "cgsccpGttSelRefCount": cgsccpGttSelRefCount,
       "cgsccpGttSelPrePrefConv": cgsccpGttSelPrePrefConv,
       "cgsccpGttSelPostPrefConv": cgsccpGttSelPostPrefConv,
       "cgsccpGttSelRowStatus": cgsccpGttSelRowStatus,
       "cgsccpGttNextSelName": cgsccpGttNextSelName,
       "cgsccpGttNextSelRefed": cgsccpGttNextSelRefed,
       "cgsccpGttGta": cgsccpGttGta,
       "cgsccpGttGtaTable": cgsccpGttGtaTable,
       "cgsccpGttGtaTableEntry": cgsccpGttGtaTableEntry,
       "cgsccpGttGtaAddr": cgsccpGttGtaAddr,
       "cgsccpGttGtaSelName": cgsccpGttGtaSelName,
       "cgsccpGttGtaResType": cgsccpGttGtaResType,
       "cgsccpGttGtaResPc": cgsccpGttGtaResPc,
       "cgsccpGttGtaResMap": cgsccpGttGtaResMap,
       "cgsccpGttGtaResAppGroup": cgsccpGttGtaResAppGroup,
       "cgsccpGttGtaTTorSSN": cgsccpGttGtaTTorSSN,
       "cgsccpGttGtaTTorSSNvalue": cgsccpGttGtaTTorSSNvalue,
       "cgsccpGttGtaRoutingInd": cgsccpGttGtaRoutingInd,
       "cgsccpGttGtaQOS": cgsccpGttGtaQOS,
       "cgsccpGttGtaAddrDisp": cgsccpGttGtaAddrDisp,
       "cgsccpGttGtaAddrLen": cgsccpGttGtaAddrLen,
       "cgsccpGttGtaAsName": cgsccpGttGtaAsName,
       "cgsccpGttGtaRowStatus": cgsccpGttGtaRowStatus,
       "cgsccpGttGtaNetwork": cgsccpGttGtaNetwork,
       "cgsccpGttAppGr": cgsccpGttAppGr,
       "cgsccpGttAppGrTable": cgsccpGttAppGrTable,
       "cgsccpGttAppGrTableEntry": cgsccpGttAppGrTableEntry,
       "cgsccpGttAppGrName": cgsccpGttAppGrName,
       "cgsccpGttAppGrCost": cgsccpGttAppGrCost,
       "cgsccpGttAppGrEntNum": cgsccpGttAppGrEntNum,
       "cgsccpGttAppGrType": cgsccpGttAppGrType,
       "cgsccpGttAppGrPc": cgsccpGttAppGrPc,
       "cgsccpGttAppGrSsn": cgsccpGttAppGrSsn,
       "cgsccpGttAppGrRi": cgsccpGttAppGrRi,
       "cgsccpGttAppGrMult": cgsccpGttAppGrMult,
       "cgsccpGttAppGrRefCount": cgsccpGttAppGrRefCount,
       "cgsccpGttAppGrAsName": cgsccpGttAppGrAsName,
       "cgsccpGttAppGrNewSsn": cgsccpGttAppGrNewSsn,
       "cgsccpGttAppGrNumUsed": cgsccpGttAppGrNumUsed,
       "cgsccpGttAppGrRowStatus": cgsccpGttAppGrRowStatus,
       "cgsccpGttAppGrNetwork": cgsccpGttAppGrNetwork,
       "cgsccpGttPref": cgsccpGttPref,
       "cgsccpGttPrefTable": cgsccpGttPrefTable,
       "cgsccpGttPrefTableEntry": cgsccpGttPrefTableEntry,
       "cgsccpGttPrefName": cgsccpGttPrefName,
       "cgsccpGttPrefInAddr": cgsccpGttPrefInAddr,
       "cgsccpGttPrefOutAddr": cgsccpGttPrefOutAddr,
       "cgsccpGttPrefTblNAI": cgsccpGttPrefTblNAI,
       "cgsccpGttPrefTblNP": cgsccpGttPrefTblNP,
       "cgsccpGttPrefItemNAI": cgsccpGttPrefItemNAI,
       "cgsccpGttPrefItemNP": cgsccpGttPrefItemNP,
       "cgsccpGttPrefRowStatus": cgsccpGttPrefRowStatus,
       "cgsccpGttTranslate": cgsccpGttTranslate,
       "cgsccpGttTranslateTable": cgsccpGttTranslateTable,
       "cgsccpGttTranslateTableEntry": cgsccpGttTranslateTableEntry,
       "cgsccpGttTranslateSlot": cgsccpGttTranslateSlot,
       "cgsccpGttTranslateEntry": cgsccpGttTranslateEntry,
       "cgsccpGttTranslateRate": cgsccpGttTranslateRate,
       "cgsccpGttTranslateTS": cgsccpGttTranslateTS,
       "cgsccpGttTranslatePhysicalIndex": cgsccpGttTranslatePhysicalIndex,
       "cgsccpGttPref2": cgsccpGttPref2,
       "cgsccpGttPref2Table": cgsccpGttPref2Table,
       "cgsccpGttPref2TableEntry": cgsccpGttPref2TableEntry,
       "cgsccpGttPref2Name": cgsccpGttPref2Name,
       "cgsccpGttPref2InAddr": cgsccpGttPref2InAddr,
       "cgsccpGttPref2OutAddr": cgsccpGttPref2OutAddr,
       "cgsccpGttPref2TblNAI": cgsccpGttPref2TblNAI,
       "cgsccpGttPref2TblNP": cgsccpGttPref2TblNP,
       "cgsccpGttPref2ItemNAI": cgsccpGttPref2ItemNAI,
       "cgsccpGttPref2ItemNP": cgsccpGttPref2ItemNP,
       "cgsccpGttPref2RowStatus": cgsccpGttPref2RowStatus,
       "cgsccpGttPref2EncodingScheme": cgsccpGttPref2EncodingScheme,
       "cgsccpGttAppGr2": cgsccpGttAppGr2,
       "cgsccpGttAppGr2Table": cgsccpGttAppGr2Table,
       "cgsccpGttAppGr2TableEntry": cgsccpGttAppGr2TableEntry,
       "cgsccpGttAppGr2Name": cgsccpGttAppGr2Name,
       "cgsccpGttAppGr2EntNum": cgsccpGttAppGr2EntNum,
       "cgsccpGttAppGr2Mult": cgsccpGttAppGr2Mult,
       "cgsccpGttAppGr2Type": cgsccpGttAppGr2Type,
       "cgsccpGttAppGr2Cost": cgsccpGttAppGr2Cost,
       "cgsccpGttAppGr2Weight": cgsccpGttAppGr2Weight,
       "cgsccpGttAppGr2Pc": cgsccpGttAppGr2Pc,
       "cgsccpGttAppGr2Ssn": cgsccpGttAppGr2Ssn,
       "cgsccpGttAppGr2Ri": cgsccpGttAppGr2Ri,
       "cgsccpGttAppGr2RefCount": cgsccpGttAppGr2RefCount,
       "cgsccpGttAppGr2AsName": cgsccpGttAppGr2AsName,
       "cgsccpGttAppGr2NewSsn": cgsccpGttAppGr2NewSsn,
       "cgsccpGttAppGr2NumUsed": cgsccpGttAppGr2NumUsed,
       "cgsccpGttAppGr2Network": cgsccpGttAppGr2Network,
       "cgsccpGttAppGr2RowStatus": cgsccpGttAppGr2RowStatus,
       "cgsccpGttErrors": cgsccpGttErrors,
       "cgsccpGttErrorsTable": cgsccpGttErrorsTable,
       "cgsccpGttErrorsTableEntry": cgsccpGttErrorsTableEntry,
       "cgsccpGttErrorsSelectorNotFound": cgsccpGttErrorsSelectorNotFound,
       "cgsccpGttErrorsIncorrectFormat": cgsccpGttErrorsIncorrectFormat,
       "cgsccpGttErrorsGtaNotFound": cgsccpGttErrorsGtaNotFound,
       "cgsccpGttErrorsHopViolation": cgsccpGttErrorsHopViolation,
       "cgsccpGttErrorsMapNotFound": cgsccpGttErrorsMapNotFound,
       "cgsccpGttErrorsUnequipedSS": cgsccpGttErrorsUnequipedSS,
       "cgsccpGttErrorsSccpUnavailable": cgsccpGttErrorsSccpUnavailable,
       "cgsccpGttErrorsDpcUnavailable": cgsccpGttErrorsDpcUnavailable,
       "cgsccpGttErrorsSsUnavailable": cgsccpGttErrorsSsUnavailable,
       "cgsccpGttErrorsDpcCongested": cgsccpGttErrorsDpcCongested,
       "cgsccpGttErrorsSsCongested": cgsccpGttErrorsSsCongested,
       "cgsccpGttErrorsRouteFailure": cgsccpGttErrorsRouteFailure,
       "cgsccpGttErrorsSccpUnqualified": cgsccpGttErrorsSccpUnqualified,
       "cgsccpGttErrorsReassUnsupported": cgsccpGttErrorsReassUnsupported,
       "cgsccpGttErrorsReassFailure": cgsccpGttErrorsReassFailure,
       "cgsccpGttErrorsSegUnsupported": cgsccpGttErrorsSegUnsupported,
       "cgsccpGttErrorsSegFailure": cgsccpGttErrorsSegFailure,
       "cgsccpSSN": cgsccpSSN,
       "cgsccpSSNTable": cgsccpSSNTable,
       "cgsccpSSNEntry": cgsccpSSNEntry,
       "cgsccpSsn": cgsccpSsn,
       "cgsccpSSNNumProhibits": cgsccpSSNNumProhibits,
       "cgsccpSSNNumAllows": cgsccpSSNNumAllows,
       "cgsccpClassSsn": cgsccpClassSsn,
       "cgsccpSSNClassTable": cgsccpSSNClassTable,
       "cgsccpSSNClassEntry": cgsccpSSNClassEntry,
       "cgsccpClassIdx": cgsccpClassIdx,
       "cgsccpSSNClassUDTMsgsSent": cgsccpSSNClassUDTMsgsSent,
       "cgsccpSSNClassUDTMsgsRcvd": cgsccpSSNClassUDTMsgsRcvd,
       "cgsccpSSNClassXUDTMsgsSent": cgsccpSSNClassXUDTMsgsSent,
       "cgsccpSSNClassXUDTMsgsRcvd": cgsccpSSNClassXUDTMsgsRcvd,
       "cgsccpSSNClassLUDTMsgsSent": cgsccpSSNClassLUDTMsgsSent,
       "cgsccpSSNClassLUDTMsgsRcvd": cgsccpSSNClassLUDTMsgsRcvd,
       "cgsccpNotificationsInfo": cgsccpNotificationsInfo,
       "cgsccpLocalDisplaySS": cgsccpLocalDisplaySS,
       "cgsccpLocalSsStatus": cgsccpLocalSsStatus,
       "ciscoGsccpMIBConform": ciscoGsccpMIBConform,
       "ciscoGsccpMIBCompliances": ciscoGsccpMIBCompliances,
       "ciscoGsccpMIBCompliance": ciscoGsccpMIBCompliance,
       "ciscoGsccpMIBComplianceRev1": ciscoGsccpMIBComplianceRev1,
       "ciscoGsccpMIBComplianceRev2": ciscoGsccpMIBComplianceRev2,
       "ciscoGsccpMIBComplianceRev3": ciscoGsccpMIBComplianceRev3,
       "ciscoGsccpMIBComplianceRev4": ciscoGsccpMIBComplianceRev4,
       "ciscoGsccpMIBComplianceRev5": ciscoGsccpMIBComplianceRev5,
       "ciscoGsccpMIBComplianceRev6": ciscoGsccpMIBComplianceRev6,
       "ciscoGsccpMIBComplianceRev7": ciscoGsccpMIBComplianceRev7,
       "ciscoGsccpMIBGroups": ciscoGsccpMIBGroups,
       "ciscoGsccpGlobalEntryGroup": ciscoGsccpGlobalEntryGroup,
       "ciscoGsccpInstTableEntryGroup": ciscoGsccpInstTableEntryGroup,
       "ciscoGsccpGttConPcGroup": ciscoGsccpGttConPcGroup,
       "ciscoGsccpGttAppGroup": ciscoGsccpGttAppGroup,
       "ciscoGsccpGttMapGroup": ciscoGsccpGttMapGroup,
       "ciscoGsccpGttSelGroup": ciscoGsccpGttSelGroup,
       "ciscoGsccpGttGtaGroup": ciscoGsccpGttGtaGroup,
       "ciscoGsccpGttPrefGroup": ciscoGsccpGttPrefGroup,
       "ciscoGsccpNotificationsGroup": ciscoGsccpNotificationsGroup,
       "ciscoGsccpGttPrefGroupRev1": ciscoGsccpGttPrefGroupRev1,
       "ciscoGsccpInstTableEntryGroupRev1": ciscoGsccpInstTableEntryGroupRev1,
       "ciscoGsccpGlobalEntryGroupRev1": ciscoGsccpGlobalEntryGroupRev1,
       "ciscoGsccpGttAppGroupRev2": ciscoGsccpGttAppGroupRev2,
       "ciscoGsccpGttGtaGroupRev2": ciscoGsccpGttGtaGroupRev2,
       "ciscoGsccpGttAppGroupRev3": ciscoGsccpGttAppGroupRev3,
       "ciscoGsccpNotificationsGroupSup1": ciscoGsccpNotificationsGroupSup1,
       "ciscoGsccpGttErrorsGroup": ciscoGsccpGttErrorsGroup,
       "ciscoGsccpGttPrefGroupSup1": ciscoGsccpGttPrefGroupSup1,
       "ciscoGsccpGlobalEntryGroupSup1": ciscoGsccpGlobalEntryGroupSup1,
       "ciscoGsccpInstTableEntryGroupSup1": ciscoGsccpInstTableEntryGroupSup1,
       "ciscoGsccpGttMapGroupSup1": ciscoGsccpGttMapGroupSup1,
       "ciscoGsccpGttErrorsGroupSup1": ciscoGsccpGttErrorsGroupSup1,
       "ciscoGsccpGttSsnGroup": ciscoGsccpGttSsnGroup,
       "ciscoGsccpGttSsnClassGroup": ciscoGsccpGttSsnClassGroup,
       "ciscoGsccpNotificationsInfoGroup": ciscoGsccpNotificationsInfoGroup,
       "ciscoGsccpNotificationsGroupSup2": ciscoGsccpNotificationsGroupSup2,
       "ciscoGsccpGttSelGroupSup1": ciscoGsccpGttSelGroupSup1}
)
