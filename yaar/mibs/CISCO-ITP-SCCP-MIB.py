# SNMP MIB module (CISCO-ITP-SCCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-SCCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:45 2026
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

(cItpSpCLLICode,
 cItpSpDisplayName) = mibBuilder.importSymbols(
    "CISCO-ITP-SP-MIB",
    "cItpSpCLLICode",
    "cItpSpDisplayName")

(CItpTcDisplayPC,
 CItpTcGtaAddr,
 CItpTcGtaDisplay,
 CItpTcGtaDisplayZB,
 CItpTcNAI,
 CItpTcNumberingPlan,
 CItpTcPointCode,
 CItpTcSubSystemNumber,
 CItpTcTableLoadStatus,
 CItpTcTranslationType,
 CItpTcXuaName) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcDisplayPC",
    "CItpTcGtaAddr",
    "CItpTcGtaDisplay",
    "CItpTcGtaDisplayZB",
    "CItpTcNAI",
    "CItpTcNumberingPlan",
    "CItpTcPointCode",
    "CItpTcSubSystemNumber",
    "CItpTcTableLoadStatus",
    "CItpTcTranslationType",
    "CItpTcXuaName")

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

ciscoItpSccpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233)
)
if mibBuilder.loadTexts:
    ciscoItpSccpMIB.setRevisions(
        ("2003-02-03 00:00",
         "2002-04-02 00:00",
         "2002-02-28 00:00",
         "2001-09-27 00:00")
    )
if mibBuilder.loadTexts:
    ciscoItpSccpMIB.setLastUpdated("200302030000Z")
if mibBuilder.loadTexts:
    ciscoItpSccpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpSccpMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpSccpMIB.setDescription("The MIB for Signaling Connection Control Part(SCCP) messages transported over Signalling System No. 7 (SS7) Network via Cisco IP Transfer Point. This MIB for provides information specified in ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signaling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT Signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signalling System No. 7. The IETF Working Group Signaling Transport (SIGTRAN) has defined MTP3 User Adaptation (M3UA) and SCCP User Adaptation (SUA) protocols. The drafts can be found at: http://www.ietf.org/html.charters/sigtran-charter.html This MIB consists of the following tables: Concerned Point Code List Table Mated Application (MAP) Table Global Title Translation (GTT) Selector Table Global Title Address (GTA) Table Application Group Table Prefix Conversion Table ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CItpSccpConPcListName(TextualConvention, OctetString):
    status = "deprecated"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 12),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with SCCP GTT Concerned Point Code list name."


class CItpSccpGttSelName(TextualConvention, OctetString):
    status = "deprecated"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 12),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with SCCP GTT Selector."


class CItpSccpGttAppName(TextualConvention, OctetString):
    status = "deprecated"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 12),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with SCCP GTT Application Group."


class CItpSccpGttPrefName(TextualConvention, OctetString):
    status = "deprecated"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 12),
    )

    if mibBuilder.loadTexts:
        description = "The configured name associated with SCCP GTT Prefix Conversion table. This name is supported as octet string containing administrative information in human-readable form. The use of control codes should be avoided. The use of newline should be avoided. The use of leading or trailing white space should be avoided."


class CItpSccpGttDisplaySS(TextualConvention, OctetString):
    status = "deprecated"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 3),
    )

    if mibBuilder.loadTexts:
        description = "The subsystem number in display format."


class CItpSccpGttAppCost(TextualConvention, Unsigned32):
    status = "deprecated"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )

    if mibBuilder.loadTexts:
        description = "The cost associated with an entry in SCCP GTT Application Group."


class CItpSccpGttAppType(TextualConvention, Integer32):
    status = "deprecated"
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


class CItpSccpGttGtaAddrLen(TextualConvention, Unsigned32):
    status = "deprecated"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Global Title Address length. It is now deprecated because GTA address length can also be zero."


class CItpSccpGttGtaAddrLenZB(TextualConvention, Unsigned32):
    status = "deprecated"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Global Title Address length. For the default GTA address, the length can be zero."


class CItpSccpGttMapType(TextualConvention, Integer32):
    status = "deprecated"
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
        description = "The list of SCCP GTT Mated Application type 'Primary' : The mated application is primary 'Backup' : The mated application is backup."


class CItpSccpGttGtaResType(TextualConvention, Integer32):
    status = "deprecated"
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


class CItpSccpGttRoutingInd(TextualConvention, Integer32):
    status = "deprecated"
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


class CItpSccpGttMapPcStatus(TextualConvention, Integer32):
    status = "deprecated"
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
        description = "The list of SCCP GTT Mated App point code status 'Allowed' : The mated application is allowed 'Prohibited' : The mated application is prohibited."


class CItpSccpGttMapSsStatus(TextualConvention, Integer32):
    status = "deprecated"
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
        description = "The list of SCCP GTT Mated App subssystem status 'Allowed' : The mated application is allowed 'Other' : The mated application is prohibited."


class CItpSccpGttMultInd(TextualConvention, Integer32):
    status = "deprecated"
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
        *(("solitary", 1),
          ("shared", 2),
          ("dominant", 3),
          ("cost", 4))
    )

    if mibBuilder.loadTexts:
        description = "The list of SCCP GTT Multiplicity Indicator 'Solitary' : The application is solitary 'Shared' : The application is shared 'Dominant' : The application is dominant 'Cost' : The application uses cost."


class CItpSccpGttMapCongStatus(TextualConvention, Integer32):
    status = "deprecated"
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


class CItpSccpGttTransType(TextualConvention, Unsigned32):
    status = "deprecated"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Translation Type (TT)."


class CItpSccpGttQOS(TextualConvention, Unsigned32):
    status = "deprecated"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Quality of Service (QOS)."


class CItpSccpGttGlobalTitleInd(TextualConvention, Unsigned32):
    status = "deprecated"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The SCCP GTT Global Title Indicator (GTI). The following values are generally used: No global title included (0), For ITU, GT includes NAI only (1), For ANSI, GT includes TT, NP and encoding scheme (1), GT includes only TT (2), GT includes TT, NP and encoding scheme (3), GT includes TT, NP, encoding scheme, NAI (4), Maximum GTI (15), Invalid GTI (253), Wild GTI (254)."
    if mibBuilder.loadTexts:
        reference = "The Global Title Indicator is defined in the International Telecommunication Union standard Q.713: Specifications of Signalling System No. 7 - Signalling Connection Control Part (SCCP) section 3.4.1 Address Indicator."


# MIB Managed Objects in the order of their OIDs

_CItpSccpMIBNotifs_ObjectIdentity = ObjectIdentity
cItpSccpMIBNotifs = _CItpSccpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 0)
)
_CItpSccpNotifications_ObjectIdentity = ObjectIdentity
cItpSccpNotifications = _CItpSccpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 0, 0)
)
_CItpSccpMIBObjects_ObjectIdentity = ObjectIdentity
cItpSccpMIBObjects = _CItpSccpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1)
)
_CItpSccpScalars_ObjectIdentity = ObjectIdentity
cItpSccpScalars = _CItpSccpScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1)
)
_CItpSccpTotalMsgs_Type = Counter32
_CItpSccpTotalMsgs_Object = MibScalar
cItpSccpTotalMsgs = _CItpSccpTotalMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 1),
    _CItpSccpTotalMsgs_Type()
)
cItpSccpTotalMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpTotalMsgs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpTotalMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpTotalMsgs.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpTotalMsgs.setDescription("This counter is incremented every time a message is handled from a local or remote subsystem(Q752/9.3).")
_CItpSccpLocalMsgs_Type = Counter32
_CItpSccpLocalMsgs_Object = MibScalar
cItpSccpLocalMsgs = _CItpSccpLocalMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 2),
    _CItpSccpLocalMsgs_Type()
)
cItpSccpLocalMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpLocalMsgs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpLocalMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpLocalMsgs.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpLocalMsgs.setDescription("This counter is incremented every time a message is handled from a local subsystem(Q752/9.4).")
_CItpSccpTotalGttMsgs_Type = Counter32
_CItpSccpTotalGttMsgs_Object = MibScalar
cItpSccpTotalGttMsgs = _CItpSccpTotalGttMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 3),
    _CItpSccpTotalGttMsgs_Type()
)
cItpSccpTotalGttMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpTotalGttMsgs.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpTotalGttMsgs.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpTotalGttMsgs.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpTotalGttMsgs.setDescription("This counter is incremented every time a message requiring global title translation (Q752/9.5) is handled.")
_CItpSccpUDTMsgsSent_Type = Counter32
_CItpSccpUDTMsgsSent_Object = MibScalar
cItpSccpUDTMsgsSent = _CItpSccpUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 4),
    _CItpSccpUDTMsgsSent_Type()
)
cItpSccpUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpUDTMsgsSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpUDTMsgsSent.setDescription("This counter is incremented every time a unitdata (UDT) message is sent (Q752/9 bis.1).")
_CItpSccpUDTSMsgsSent_Type = Counter32
_CItpSccpUDTSMsgsSent_Object = MibScalar
cItpSccpUDTSMsgsSent = _CItpSccpUDTSMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 5),
    _CItpSccpUDTSMsgsSent_Type()
)
cItpSccpUDTSMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpUDTSMsgsSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpUDTSMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpUDTSMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpUDTSMsgsSent.setDescription("This counter is incremented every time a unitdata service (UDTS) message is sent (Q752/9 bis.2).")
_CItpSccpUDTMsgsRcvd_Type = Counter32
_CItpSccpUDTMsgsRcvd_Object = MibScalar
cItpSccpUDTMsgsRcvd = _CItpSccpUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 6),
    _CItpSccpUDTMsgsRcvd_Type()
)
cItpSccpUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpUDTMsgsRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpUDTMsgsRcvd.setDescription("This counter is incremented every time a unitdata (UDT) message is received (Q752/9 bis.3).")
_CItpSccpUDTSMsgsRcvd_Type = Counter32
_CItpSccpUDTSMsgsRcvd_Object = MibScalar
cItpSccpUDTSMsgsRcvd = _CItpSccpUDTSMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 7),
    _CItpSccpUDTSMsgsRcvd_Type()
)
cItpSccpUDTSMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpUDTSMsgsRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpUDTSMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpUDTSMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpUDTSMsgsRcvd.setDescription("This counter is incremented every time a unitdata service (UDTS) message is received (Q752/9 bis.4).")
_CItpSccpXUDTMsgsSent_Type = Counter32
_CItpSccpXUDTMsgsSent_Object = MibScalar
cItpSccpXUDTMsgsSent = _CItpSccpXUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 8),
    _CItpSccpXUDTMsgsSent_Type()
)
cItpSccpXUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpXUDTMsgsSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpXUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpXUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpXUDTMsgsSent.setDescription("This counter is incremented every time a extended unitdata (XUDT) message is sent (Q752/9 bis.13).")
_CItpSccpXUDTSMsgsSent_Type = Counter32
_CItpSccpXUDTSMsgsSent_Object = MibScalar
cItpSccpXUDTSMsgsSent = _CItpSccpXUDTSMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 9),
    _CItpSccpXUDTSMsgsSent_Type()
)
cItpSccpXUDTSMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpXUDTSMsgsSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpXUDTSMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpXUDTSMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpXUDTSMsgsSent.setDescription("This counter is incremented every time a extended unitdata service (XUDTS) message is sent (Q752/9 bis.14).")
_CItpSccpXUDTMsgsRcvd_Type = Counter32
_CItpSccpXUDTMsgsRcvd_Object = MibScalar
cItpSccpXUDTMsgsRcvd = _CItpSccpXUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 10),
    _CItpSccpXUDTMsgsRcvd_Type()
)
cItpSccpXUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpXUDTMsgsRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpXUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpXUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpXUDTMsgsRcvd.setDescription("This counter is incremented every time a extended unitdata (XUDT) message is received (Q752/9 bis.15).")
_CItpSccpXUDTSMsgsRcvd_Type = Counter32
_CItpSccpXUDTSMsgsRcvd_Object = MibScalar
cItpSccpXUDTSMsgsRcvd = _CItpSccpXUDTSMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 11),
    _CItpSccpXUDTSMsgsRcvd_Type()
)
cItpSccpXUDTSMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpXUDTSMsgsRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpXUDTSMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpXUDTSMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpXUDTSMsgsRcvd.setDescription("This counter is incremented every time a extended unitdata service (XUDTS) message is received (Q752/9 bis.16).")
_CItpSccpLUDTMsgsSent_Type = Counter32
_CItpSccpLUDTMsgsSent_Object = MibScalar
cItpSccpLUDTMsgsSent = _CItpSccpLUDTMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 12),
    _CItpSccpLUDTMsgsSent_Type()
)
cItpSccpLUDTMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpLUDTMsgsSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpLUDTMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpLUDTMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpLUDTMsgsSent.setDescription("This counter is incremented every time a long unitdata (LUDT) message is sent (Q752/9 bis.17).")
_CItpSccpLUDTSMsgsSent_Type = Counter32
_CItpSccpLUDTSMsgsSent_Object = MibScalar
cItpSccpLUDTSMsgsSent = _CItpSccpLUDTSMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 13),
    _CItpSccpLUDTSMsgsSent_Type()
)
cItpSccpLUDTSMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpLUDTSMsgsSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpLUDTSMsgsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpLUDTSMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpLUDTSMsgsSent.setDescription("This counter is incremented every time a long unitdata (LUDT) service message is sent (Q752/9 bis.18).")
_CItpSccpLUDTMsgsRcvd_Type = Counter32
_CItpSccpLUDTMsgsRcvd_Object = MibScalar
cItpSccpLUDTMsgsRcvd = _CItpSccpLUDTMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 14),
    _CItpSccpLUDTMsgsRcvd_Type()
)
cItpSccpLUDTMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpLUDTMsgsRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpLUDTMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpLUDTMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpLUDTMsgsRcvd.setDescription("This counter is incremented every time a long unitdata (LUDT) message is received (Q752/9 bis.19).")
_CItpSccpLUDTSMsgsRcvd_Type = Counter32
_CItpSccpLUDTSMsgsRcvd_Object = MibScalar
cItpSccpLUDTSMsgsRcvd = _CItpSccpLUDTSMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 15),
    _CItpSccpLUDTSMsgsRcvd_Type()
)
cItpSccpLUDTSMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpLUDTSMsgsRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpLUDTSMsgsRcvd.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpLUDTSMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpLUDTSMsgsRcvd.setDescription("This counter is incremented every time a long unitdata (LUDT) service message is received (Q752/9 bis.20).")
_CItpSccpCrToMtp_Type = Counter32
_CItpSccpCrToMtp_Object = MibScalar
cItpSccpCrToMtp = _CItpSccpCrToMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 16),
    _CItpSccpCrToMtp_Type()
)
cItpSccpCrToMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpCrToMtp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpCrToMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpCrToMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpCrToMtp.setDescription("This counter is incremented every time a Connection Request(CR) messages sent to MTP. This count include ISDN-UP with embedded CRs (Q752/9 bis.5).")
_CItpSccpCrefToMtp_Type = Counter32
_CItpSccpCrefToMtp_Object = MibScalar
cItpSccpCrefToMtp = _CItpSccpCrefToMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 17),
    _CItpSccpCrefToMtp_Type()
)
cItpSccpCrefToMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpCrefToMtp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpCrefToMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpCrefToMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpCrefToMtp.setDescription("This counter is incremented every time a Connection Refusal (CREF) message is sent to MTP (Q752/9 bis.6).")
_CItpSccpCrFromMtp_Type = Counter32
_CItpSccpCrFromMtp_Object = MibScalar
cItpSccpCrFromMtp = _CItpSccpCrFromMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 18),
    _CItpSccpCrFromMtp_Type()
)
cItpSccpCrFromMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpCrFromMtp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpCrFromMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpCrFromMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpCrFromMtp.setDescription("This counter is incremented every time a Connection Reguest messages received from MTP. This count inlcudes ISDN- UP with embedded CRs (Q752/9 bis.7).")
_CItpSccpCrefFromMtp_Type = Counter32
_CItpSccpCrefFromMtp_Object = MibScalar
cItpSccpCrefFromMtp = _CItpSccpCrefFromMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 19),
    _CItpSccpCrefFromMtp_Type()
)
cItpSccpCrefFromMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpCrefFromMtp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpCrefFromMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpCrefFromMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpCrefFromMtp.setDescription("This counter is incremented every time a Connection Refusal (CREF) message is received from MTP (Q752/9 bis.8).")
_CItpSccpRsrToMtp_Type = Counter32
_CItpSccpRsrToMtp_Object = MibScalar
cItpSccpRsrToMtp = _CItpSccpRsrToMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 20),
    _CItpSccpRsrToMtp_Type()
)
cItpSccpRsrToMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpRsrToMtp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpRsrToMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpRsrToMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpRsrToMtp.setDescription("This counter is incremented every time a Reset Request (RSR) message is sent to MTP (Q752/9 bis.9).")
_CItpSccpRsrFromMtp_Type = Counter32
_CItpSccpRsrFromMtp_Object = MibScalar
cItpSccpRsrFromMtp = _CItpSccpRsrFromMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 21),
    _CItpSccpRsrFromMtp_Type()
)
cItpSccpRsrFromMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpRsrFromMtp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpRsrFromMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpRsrFromMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpRsrFromMtp.setDescription("This counter is incremented every time a Reset Request (RSR) message is received from MTP (Q752/9 bis.10).")
_CItpSccpErrToMtp_Type = Counter32
_CItpSccpErrToMtp_Object = MibScalar
cItpSccpErrToMtp = _CItpSccpErrToMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 22),
    _CItpSccpErrToMtp_Type()
)
cItpSccpErrToMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpErrToMtp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpErrToMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpErrToMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpErrToMtp.setDescription("This counter is incremented every time a Error Message (ERR) message is sent to MTP (Q752/9 bis.11).")
_CItpSccpErrFromMtp_Type = Counter32
_CItpSccpErrFromMtp_Object = MibScalar
cItpSccpErrFromMtp = _CItpSccpErrFromMtp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 23),
    _CItpSccpErrFromMtp_Type()
)
cItpSccpErrFromMtp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpErrFromMtp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpErrFromMtp.setUnits("packets")
if mibBuilder.loadTexts:
    cItpSccpErrFromMtp.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 9.")
if mibBuilder.loadTexts:
    cItpSccpErrFromMtp.setDescription("This counter is incremented every time a Error Message (ERR) message is received from MTP (Q752/9 bis.12).")
_CItpSccpCpcConfigLastChanged_Type = TimeStamp
_CItpSccpCpcConfigLastChanged_Object = MibScalar
cItpSccpCpcConfigLastChanged = _CItpSccpCpcConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 24),
    _CItpSccpCpcConfigLastChanged_Type()
)
cItpSccpCpcConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpCpcConfigLastChanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpCpcConfigLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the cItpSccpGttConPcTable. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the Concerned Point Code Table.")
_CItpSccpMapConfigLastChanged_Type = TimeStamp
_CItpSccpMapConfigLastChanged_Object = MibScalar
cItpSccpMapConfigLastChanged = _CItpSccpMapConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 25),
    _CItpSccpMapConfigLastChanged_Type()
)
cItpSccpMapConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpMapConfigLastChanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpMapConfigLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the cItpSccpGttMapTable. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the Mated Application Table.")
_CItpSccpSelConfigLastChanged_Type = TimeStamp
_CItpSccpSelConfigLastChanged_Object = MibScalar
cItpSccpSelConfigLastChanged = _CItpSccpSelConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 26),
    _CItpSccpSelConfigLastChanged_Type()
)
cItpSccpSelConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpSelConfigLastChanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpSelConfigLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the cItpSccpGttSelTable. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the GTT Selector Table.")
_CItpSccpGtaConfigLastChanged_Type = TimeStamp
_CItpSccpGtaConfigLastChanged_Object = MibScalar
cItpSccpGtaConfigLastChanged = _CItpSccpGtaConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 27),
    _CItpSccpGtaConfigLastChanged_Type()
)
cItpSccpGtaConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGtaConfigLastChanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGtaConfigLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the cItpSccpGttGtaTable. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the GTT Global Title Address Table.")
_CItpSccpAppConfigLastChanged_Type = TimeStamp
_CItpSccpAppConfigLastChanged_Object = MibScalar
cItpSccpAppConfigLastChanged = _CItpSccpAppConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 28),
    _CItpSccpAppConfigLastChanged_Type()
)
cItpSccpAppConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpAppConfigLastChanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpAppConfigLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the cItpSccpGttAppTable. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the GTT Application Group Table.")


class _CItpSccpGttMapStateNotifEnabled_Type(TruthValue):
    """Custom type cItpSccpGttMapStateNotifEnabled based on TruthValue"""
    defaultValue = 2


_CItpSccpGttMapStateNotifEnabled_Type.__name__ = "TruthValue"
_CItpSccpGttMapStateNotifEnabled_Object = MibScalar
cItpSccpGttMapStateNotifEnabled = _CItpSccpGttMapStateNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 29),
    _CItpSccpGttMapStateNotifEnabled_Type()
)
cItpSccpGttMapStateNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpSccpGttMapStateNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapStateNotifEnabled.setDescription("The SP linkset notification truth value. 'true' Indicates that the cItpSccpGttMapStateChange notification is to be generated when the state changes. That is, the notification generation is enabled. 'false' Indicates that the cItpSccpGttMapStateChange notification generation is disabled.")
_CItpSccpPrefConfigLastChanged_Type = TimeStamp
_CItpSccpPrefConfigLastChanged_Object = MibScalar
cItpSccpPrefConfigLastChanged = _CItpSccpPrefConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 30),
    _CItpSccpPrefConfigLastChanged_Type()
)
cItpSccpPrefConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpPrefConfigLastChanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpPrefConfigLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the cItpSccpGttPrefTable. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the GTT Prefix Conversion Table.")
_CItpSccpGttConfigLoad_Type = TimeStamp
_CItpSccpGttConfigLoad_Object = MibScalar
cItpSccpGttConfigLoad = _CItpSccpGttConfigLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 31),
    _CItpSccpGttConfigLoad_Type()
)
cItpSccpGttConfigLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttConfigLoad.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttConfigLoad.setDescription("The value of sysUpTime at the time of the last load of the GTT table using file format.")
_CItpSccpGttConfigLoadStatus_Type = CItpTcTableLoadStatus
_CItpSccpGttConfigLoadStatus_Object = MibScalar
cItpSccpGttConfigLoadStatus = _CItpSccpGttConfigLoadStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 1, 32),
    _CItpSccpGttConfigLoadStatus_Type()
)
cItpSccpGttConfigLoadStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttConfigLoadStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttConfigLoadStatus.setDescription("The status of the deprecatedload or status from the prior load operation.")
_CItpSccpGttConPc_ObjectIdentity = ObjectIdentity
cItpSccpGttConPc = _CItpSccpGttConPc_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 2)
)
_CItpSccpGttConPcTable_Object = MibTable
cItpSccpGttConPcTable = _CItpSccpGttConPcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cItpSccpGttConPcTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttConPcTable.setDescription("A table of concerned point codes.")
_CItpSccpGttConPcTableEntry_Object = MibTableRow
cItpSccpGttConPcTableEntry = _CItpSccpGttConPcTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 2, 1, 1)
)
cItpSccpGttConPcTableEntry.setIndexNames(
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttConPcListName"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttConPointCode"),
)
if mibBuilder.loadTexts:
    cItpSccpGttConPcTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttConPcTableEntry.setDescription("A list of concerned point codes.")
_CItpSccpGttConPcListName_Type = CItpSccpConPcListName
_CItpSccpGttConPcListName_Object = MibTableColumn
cItpSccpGttConPcListName = _CItpSccpGttConPcListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 2, 1, 1, 1),
    _CItpSccpGttConPcListName_Type()
)
cItpSccpGttConPcListName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttConPcListName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttConPcListName.setDescription("The name of the Concerned Point Code list.")
_CItpSccpGttConPointCode_Type = CItpTcPointCode
_CItpSccpGttConPointCode_Object = MibTableColumn
cItpSccpGttConPointCode = _CItpSccpGttConPointCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 2, 1, 1, 2),
    _CItpSccpGttConPointCode_Type()
)
cItpSccpGttConPointCode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttConPointCode.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttConPointCode.setDescription("The concerned point code for SCCP GTT.")


class _CItpSccpGttConPcRefCount_Type(Unsigned32):
    """Custom type cItpSccpGttConPcRefCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CItpSccpGttConPcRefCount_Type.__name__ = "Unsigned32"
_CItpSccpGttConPcRefCount_Object = MibTableColumn
cItpSccpGttConPcRefCount = _CItpSccpGttConPcRefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 2, 1, 1, 3),
    _CItpSccpGttConPcRefCount_Type()
)
cItpSccpGttConPcRefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttConPcRefCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttConPcRefCount.setDescription("The reference count for this list.")
_CItpSccpGttMap_ObjectIdentity = ObjectIdentity
cItpSccpGttMap = _CItpSccpGttMap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3)
)
_CItpSccpGttMapTable_Object = MibTable
cItpSccpGttMapTable = _CItpSccpGttMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cItpSccpGttMapTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapTable.setDescription("A table of SCCP GTT Mated Application (MAP) entries.")
_CItpSccpGttMapTableEntry_Object = MibTableRow
cItpSccpGttMapTableEntry = _CItpSccpGttMapTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1)
)
cItpSccpGttMapTableEntry.setIndexNames(
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttMapPc"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttMapSsn"),
)
if mibBuilder.loadTexts:
    cItpSccpGttMapTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapTableEntry.setDescription("A list of SCCP GTT MAP attributes.")
_CItpSccpGttMapPc_Type = CItpTcPointCode
_CItpSccpGttMapPc_Object = MibTableColumn
cItpSccpGttMapPc = _CItpSccpGttMapPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 1),
    _CItpSccpGttMapPc_Type()
)
cItpSccpGttMapPc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttMapPc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapPc.setDescription("The point code for GTT MAP entry.")
_CItpSccpGttMapSsn_Type = CItpTcSubSystemNumber
_CItpSccpGttMapSsn_Object = MibTableColumn
cItpSccpGttMapSsn = _CItpSccpGttMapSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 2),
    _CItpSccpGttMapSsn_Type()
)
cItpSccpGttMapSsn.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsn.setDescription("The subsystem number (SSN) for GTT MAP entry.")
_CItpSccpGttMapDisplayPC_Type = CItpTcDisplayPC
_CItpSccpGttMapDisplayPC_Object = MibTableColumn
cItpSccpGttMapDisplayPC = _CItpSccpGttMapDisplayPC_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 3),
    _CItpSccpGttMapDisplayPC_Type()
)
cItpSccpGttMapDisplayPC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapDisplayPC.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapDisplayPC.setDescription("The MAP point code in display format.")
_CItpSccpGttMapDisplaySS_Type = CItpSccpGttDisplaySS
_CItpSccpGttMapDisplaySS_Object = MibTableColumn
cItpSccpGttMapDisplaySS = _CItpSccpGttMapDisplaySS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 4),
    _CItpSccpGttMapDisplaySS_Type()
)
cItpSccpGttMapDisplaySS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapDisplaySS.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapDisplaySS.setDescription("The MAP subsystem number in display format.")
_CItpSccpGttMapType_Type = CItpSccpGttMapType
_CItpSccpGttMapType_Object = MibTableColumn
cItpSccpGttMapType = _CItpSccpGttMapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 5),
    _CItpSccpGttMapType_Type()
)
cItpSccpGttMapType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapType.setDescription("The GTT MAP subsystem type.")
_CItpSccpGttMapPcStatus_Type = CItpSccpGttMapPcStatus
_CItpSccpGttMapPcStatus_Object = MibTableColumn
cItpSccpGttMapPcStatus = _CItpSccpGttMapPcStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 6),
    _CItpSccpGttMapPcStatus_Type()
)
cItpSccpGttMapPcStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapPcStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapPcStatus.setDescription("The GTT MAP point code status.")
_CItpSccpGttMapSsStatus_Type = CItpSccpGttMapSsStatus
_CItpSccpGttMapSsStatus_Object = MibTableColumn
cItpSccpGttMapSsStatus = _CItpSccpGttMapSsStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 7),
    _CItpSccpGttMapSsStatus_Type()
)
cItpSccpGttMapSsStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsStatus.setDescription("The GTT MAP subsystem status.")
_CItpSccpGttMapMultInd_Type = CItpSccpGttMultInd
_CItpSccpGttMapMultInd_Object = MibTableColumn
cItpSccpGttMapMultInd = _CItpSccpGttMapMultInd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 8),
    _CItpSccpGttMapMultInd_Type()
)
cItpSccpGttMapMultInd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapMultInd.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapMultInd.setDescription("The GTT mated application multiplicity indicator.")
_CItpSccpGttMapBackupPc_Type = CItpTcPointCode
_CItpSccpGttMapBackupPc_Object = MibTableColumn
cItpSccpGttMapBackupPc = _CItpSccpGttMapBackupPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 9),
    _CItpSccpGttMapBackupPc_Type()
)
cItpSccpGttMapBackupPc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapBackupPc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapBackupPc.setDescription("The backup point code for the mated Application.")
_CItpSccpGttMapBackupSsn_Type = CItpTcSubSystemNumber
_CItpSccpGttMapBackupSsn_Object = MibTableColumn
cItpSccpGttMapBackupSsn = _CItpSccpGttMapBackupSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 10),
    _CItpSccpGttMapBackupSsn_Type()
)
cItpSccpGttMapBackupSsn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapBackupSsn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapBackupSsn.setDescription("The backup subsystem number for the mated Application.")
_CItpSccpGttMapConPcList_Type = CItpSccpConPcListName
_CItpSccpGttMapConPcList_Object = MibTableColumn
cItpSccpGttMapConPcList = _CItpSccpGttMapConPcList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 11),
    _CItpSccpGttMapConPcList_Type()
)
cItpSccpGttMapConPcList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapConPcList.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapConPcList.setDescription("The concerned point code list for the mated Application.")
_CItpSccpGttMapReRouteOnCong_Type = TruthValue
_CItpSccpGttMapReRouteOnCong_Object = MibTableColumn
cItpSccpGttMapReRouteOnCong = _CItpSccpGttMapReRouteOnCong_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 12),
    _CItpSccpGttMapReRouteOnCong_Type()
)
cItpSccpGttMapReRouteOnCong.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapReRouteOnCong.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapReRouteOnCong.setDescription("The GTT Mated App re-route on congestion truth value. 'true' Re-routing on congestion is enabled. 'false' Re-routing on congestion is disabled.")
_CItpSccpGttMapAdjacent_Type = TruthValue
_CItpSccpGttMapAdjacent_Object = MibTableColumn
cItpSccpGttMapAdjacent = _CItpSccpGttMapAdjacent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 13),
    _CItpSccpGttMapAdjacent_Type()
)
cItpSccpGttMapAdjacent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapAdjacent.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapAdjacent.setDescription("The GTT Mated App Point Code adjacent truth value. 'true' Indicates that MAP PC is adjacent. 'false' Indicates that MAP PC is not adjacent.")
_CItpSccpGttMapLastSsUsed_Type = TruthValue
_CItpSccpGttMapLastSsUsed_Object = MibTableColumn
cItpSccpGttMapLastSsUsed = _CItpSccpGttMapLastSsUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 14),
    _CItpSccpGttMapLastSsUsed_Type()
)
cItpSccpGttMapLastSsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapLastSsUsed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapLastSsUsed.setDescription("The GTT MAP last subsystem used truth value. 'true' It is the last used subsystem. 'false' It is not the last used subsystem.")
_CItpSccpGttMapUsed_Type = Counter32
_CItpSccpGttMapUsed_Object = MibTableColumn
cItpSccpGttMapUsed = _CItpSccpGttMapUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 15),
    _CItpSccpGttMapUsed_Type()
)
cItpSccpGttMapUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapUsed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapUsed.setUnits("messages")
if mibBuilder.loadTexts:
    cItpSccpGttMapUsed.setDescription("This counter is incremented every time a message is routed by the GTT Mated Application.")
_CItpSccpGttMapAltUsed_Type = Counter32
_CItpSccpGttMapAltUsed_Object = MibTableColumn
cItpSccpGttMapAltUsed = _CItpSccpGttMapAltUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 16),
    _CItpSccpGttMapAltUsed_Type()
)
cItpSccpGttMapAltUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapAltUsed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapAltUsed.setUnits("messages")
if mibBuilder.loadTexts:
    cItpSccpGttMapAltUsed.setDescription("This counter is incremented every time a message is re-routed on congestion by the GTT Mated Application.")
_CItpSccpGttMapSccpUnavail_Type = Counter32
_CItpSccpGttMapSccpUnavail_Object = MibTableColumn
cItpSccpGttMapSccpUnavail = _CItpSccpGttMapSccpUnavail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 17),
    _CItpSccpGttMapSccpUnavail_Type()
)
cItpSccpGttMapSccpUnavail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapSccpUnavail.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapSccpUnavail.setUnits("occurrences")
if mibBuilder.loadTexts:
    cItpSccpGttMapSccpUnavail.setDescription("This counter is incremented every time a SCCP is unavailable at the GTT Mated Application.")
_CItpSccpGttMapPcUnavail_Type = Counter32
_CItpSccpGttMapPcUnavail_Object = MibTableColumn
cItpSccpGttMapPcUnavail = _CItpSccpGttMapPcUnavail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 18),
    _CItpSccpGttMapPcUnavail_Type()
)
cItpSccpGttMapPcUnavail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapPcUnavail.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapPcUnavail.setUnits("occurrences")
if mibBuilder.loadTexts:
    cItpSccpGttMapPcUnavail.setDescription("This counter is incremented every time a point code is unavailable at the GTT Mated Application.")
_CItpSccpGttMapSsUnavail_Type = Counter32
_CItpSccpGttMapSsUnavail_Object = MibTableColumn
cItpSccpGttMapSsUnavail = _CItpSccpGttMapSsUnavail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 19),
    _CItpSccpGttMapSsUnavail_Type()
)
cItpSccpGttMapSsUnavail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsUnavail.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsUnavail.setUnits("occurrences")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsUnavail.setDescription("This counter is incremented every time a subsystem is unavailable at the GTT Mated Application.")
_CItpSccpGttMapPcCongested_Type = Counter32
_CItpSccpGttMapPcCongested_Object = MibTableColumn
cItpSccpGttMapPcCongested = _CItpSccpGttMapPcCongested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 20),
    _CItpSccpGttMapPcCongested_Type()
)
cItpSccpGttMapPcCongested.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapPcCongested.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapPcCongested.setUnits("occurrences")
if mibBuilder.loadTexts:
    cItpSccpGttMapPcCongested.setDescription("This counter is incremented every time a point code is congested at the GTT Mated Application.")
_CItpSccpGttMapSsCongested_Type = Counter32
_CItpSccpGttMapSsCongested_Object = MibTableColumn
cItpSccpGttMapSsCongested = _CItpSccpGttMapSsCongested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 21),
    _CItpSccpGttMapSsCongested_Type()
)
cItpSccpGttMapSsCongested.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsCongested.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsCongested.setUnits("occurrences")
if mibBuilder.loadTexts:
    cItpSccpGttMapSsCongested.setDescription("This counter is incremented every time a subsystem is congested at the GTT Mated Application.")
_CItpSccpGttMapMtp3Fail_Type = Counter32
_CItpSccpGttMapMtp3Fail_Object = MibTableColumn
cItpSccpGttMapMtp3Fail = _CItpSccpGttMapMtp3Fail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 22),
    _CItpSccpGttMapMtp3Fail_Type()
)
cItpSccpGttMapMtp3Fail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapMtp3Fail.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapMtp3Fail.setUnits("occurrences")
if mibBuilder.loadTexts:
    cItpSccpGttMapMtp3Fail.setDescription("This counter is incremented every time a the MTP3 layer failed at the GTT Mated Application.")


class _CItpSccpGttMapRefCount_Type(Unsigned32):
    """Custom type cItpSccpGttMapRefCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CItpSccpGttMapRefCount_Type.__name__ = "Unsigned32"
_CItpSccpGttMapRefCount_Object = MibTableColumn
cItpSccpGttMapRefCount = _CItpSccpGttMapRefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 23),
    _CItpSccpGttMapRefCount_Type()
)
cItpSccpGttMapRefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapRefCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapRefCount.setDescription("The reference count for this MAP entry.")
_CItpSccpGttMapCongStatus_Type = CItpSccpGttMapCongStatus
_CItpSccpGttMapCongStatus_Object = MibTableColumn
cItpSccpGttMapCongStatus = _CItpSccpGttMapCongStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 3, 1, 1, 24),
    _CItpSccpGttMapCongStatus_Type()
)
cItpSccpGttMapCongStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttMapCongStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapCongStatus.setDescription("The status of congestion level for this MAP point code.")
_CItpSccpGttSel_ObjectIdentity = ObjectIdentity
cItpSccpGttSel = _CItpSccpGttSel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4)
)
_CItpSccpGttSelTable_Object = MibTable
cItpSccpGttSelTable = _CItpSccpGttSelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cItpSccpGttSelTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelTable.setDescription("A table of SCCP GTT Selector entries.")
_CItpSccpGttSelTableEntry_Object = MibTableRow
cItpSccpGttSelTableEntry = _CItpSccpGttSelTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1)
)
cItpSccpGttSelTableEntry.setIndexNames(
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttSelTT"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttSelNAI"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttSelNP"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttSelGTI"),
)
if mibBuilder.loadTexts:
    cItpSccpGttSelTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelTableEntry.setDescription("A list of SCCP GTT Selector attributes.")
_CItpSccpGttSelTT_Type = CItpSccpGttTransType
_CItpSccpGttSelTT_Object = MibTableColumn
cItpSccpGttSelTT = _CItpSccpGttSelTT_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 1),
    _CItpSccpGttSelTT_Type()
)
cItpSccpGttSelTT.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttSelTT.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelTT.setDescription("Translation Type (TT) for this GTT Selector.")
_CItpSccpGttSelNAI_Type = CItpTcNAI
_CItpSccpGttSelNAI_Object = MibTableColumn
cItpSccpGttSelNAI = _CItpSccpGttSelNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 2),
    _CItpSccpGttSelNAI_Type()
)
cItpSccpGttSelNAI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttSelNAI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelNAI.setDescription("Nature of Address Indicator (NAI) for GTT Selector.")
_CItpSccpGttSelNP_Type = CItpTcNumberingPlan
_CItpSccpGttSelNP_Object = MibTableColumn
cItpSccpGttSelNP = _CItpSccpGttSelNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 3),
    _CItpSccpGttSelNP_Type()
)
cItpSccpGttSelNP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttSelNP.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelNP.setDescription("Numbering Plan (NP) for this GTT Selector.")
_CItpSccpGttSelGTI_Type = CItpSccpGttGlobalTitleInd
_CItpSccpGttSelGTI_Object = MibTableColumn
cItpSccpGttSelGTI = _CItpSccpGttSelGTI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 4),
    _CItpSccpGttSelGTI_Type()
)
cItpSccpGttSelGTI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttSelGTI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelGTI.setDescription("Global Title Indicator (GTI) for this GTT Selector.")
_CItpSccpGttSelName_Type = CItpSccpGttSelName
_CItpSccpGttSelName_Object = MibTableColumn
cItpSccpGttSelName = _CItpSccpGttSelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 5),
    _CItpSccpGttSelName_Type()
)
cItpSccpGttSelName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttSelName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelName.setDescription("The name of the GTT selector.")
_CItpSccpGttSelNumPerf_Type = Counter32
_CItpSccpGttSelNumPerf_Object = MibTableColumn
cItpSccpGttSelNumPerf = _CItpSccpGttSelNumPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 6),
    _CItpSccpGttSelNumPerf_Type()
)
cItpSccpGttSelNumPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttSelNumPerf.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelNumPerf.setDescription("This counter is incremented every time a global title translations is performed using this GTT Selector.")
_CItpSccpGttSelNotFound_Type = Counter32
_CItpSccpGttSelNotFound_Object = MibTableColumn
cItpSccpGttSelNotFound = _CItpSccpGttSelNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 7),
    _CItpSccpGttSelNotFound_Type()
)
cItpSccpGttSelNotFound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttSelNotFound.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelNotFound.setDescription("This counter is incremented every time a global title title translations was required and a selector was not found.")
_CItpSccpGttSelQOS_Type = CItpSccpGttQOS
_CItpSccpGttSelQOS_Object = MibTableColumn
cItpSccpGttSelQOS = _CItpSccpGttSelQOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 8),
    _CItpSccpGttSelQOS_Type()
)
cItpSccpGttSelQOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttSelQOS.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelQOS.setDescription("The SCCP GTT Selector specifies the QOS.")


class _CItpSccpGttSelRefCount_Type(Unsigned32):
    """Custom type cItpSccpGttSelRefCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CItpSccpGttSelRefCount_Type.__name__ = "Unsigned32"
_CItpSccpGttSelRefCount_Object = MibTableColumn
cItpSccpGttSelRefCount = _CItpSccpGttSelRefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 9),
    _CItpSccpGttSelRefCount_Type()
)
cItpSccpGttSelRefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttSelRefCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelRefCount.setDescription("The reference count for this GTT Selector.")
_CItpSccpGttPrePrefConv_Type = CItpSccpGttPrefName
_CItpSccpGttPrePrefConv_Object = MibTableColumn
cItpSccpGttPrePrefConv = _CItpSccpGttPrePrefConv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 10),
    _CItpSccpGttPrePrefConv_Type()
)
cItpSccpGttPrePrefConv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttPrePrefConv.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrePrefConv.setDescription("The Prefix Conversion Table is used to convert GTA digits. This object specifies that the conversion occurs 'before' global title translation.")
_CItpSccpGttPostPrefConv_Type = CItpSccpGttPrefName
_CItpSccpGttPostPrefConv_Object = MibTableColumn
cItpSccpGttPostPrefConv = _CItpSccpGttPostPrefConv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 4, 1, 1, 11),
    _CItpSccpGttPostPrefConv_Type()
)
cItpSccpGttPostPrefConv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttPostPrefConv.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPostPrefConv.setDescription("The Prefix Conversion Table is used to convert GTA digits. This object specifies that the conversion occurs 'after' global title translation.")
_CItpSccpGttGta_ObjectIdentity = ObjectIdentity
cItpSccpGttGta = _CItpSccpGttGta_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5)
)
_CItpSccpGttGtaTable_Object = MibTable
cItpSccpGttGtaTable = _CItpSccpGttGtaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cItpSccpGttGtaTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaTable.setDescription("A table of SCCP Global Title Address entries.")
_CItpSccpGttGtaTableEntry_Object = MibTableRow
cItpSccpGttGtaTableEntry = _CItpSccpGttGtaTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1)
)
cItpSccpGttGtaTableEntry.setIndexNames(
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaTT"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaNAI"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaNP"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaGTI"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAddr"),
)
if mibBuilder.loadTexts:
    cItpSccpGttGtaTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaTableEntry.setDescription("A list of SCCP Global Title Address attributes.")
_CItpSccpGttGtaTT_Type = CItpSccpGttTransType
_CItpSccpGttGtaTT_Object = MibTableColumn
cItpSccpGttGtaTT = _CItpSccpGttGtaTT_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 1),
    _CItpSccpGttGtaTT_Type()
)
cItpSccpGttGtaTT.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttGtaTT.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaTT.setDescription("Translation Type (TT) for this Global Title Address.")
_CItpSccpGttGtaNAI_Type = CItpTcNAI
_CItpSccpGttGtaNAI_Object = MibTableColumn
cItpSccpGttGtaNAI = _CItpSccpGttGtaNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 2),
    _CItpSccpGttGtaNAI_Type()
)
cItpSccpGttGtaNAI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttGtaNAI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaNAI.setDescription("Nature of Address Indicator (NAI) for Global Title Address.")
_CItpSccpGttGtaNP_Type = CItpTcNumberingPlan
_CItpSccpGttGtaNP_Object = MibTableColumn
cItpSccpGttGtaNP = _CItpSccpGttGtaNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 3),
    _CItpSccpGttGtaNP_Type()
)
cItpSccpGttGtaNP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttGtaNP.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaNP.setDescription("Numbering Plan (NP) for this Global Title Address.")
_CItpSccpGttGtaGTI_Type = CItpSccpGttGlobalTitleInd
_CItpSccpGttGtaGTI_Object = MibTableColumn
cItpSccpGttGtaGTI = _CItpSccpGttGtaGTI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 4),
    _CItpSccpGttGtaGTI_Type()
)
cItpSccpGttGtaGTI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttGtaGTI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaGTI.setDescription("Global Title Indicator (GTI) for this Global Title Address.")
_CItpSccpGttGtaAddr_Type = CItpTcGtaAddr
_CItpSccpGttGtaAddr_Object = MibTableColumn
cItpSccpGttGtaAddr = _CItpSccpGttGtaAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 5),
    _CItpSccpGttGtaAddr_Type()
)
cItpSccpGttGtaAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddr.setDescription("The Global Title Address is 8 octets of the Called Party Address (CDPA).")
_CItpSccpGttGtaAddrDisp_Type = CItpTcGtaDisplay
_CItpSccpGttGtaAddrDisp_Object = MibTableColumn
cItpSccpGttGtaAddrDisp = _CItpSccpGttGtaAddrDisp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 6),
    _CItpSccpGttGtaAddrDisp_Type()
)
cItpSccpGttGtaAddrDisp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddrDisp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddrDisp.setDescription("The ASCII display string of Global Title Address of 15 hex digits of the Called Party Address (CDPA). This object is deprecated so as to allow a null display string for a 'default' GTA.")
_CItpSccpGttGtaAddrLen_Type = CItpSccpGttGtaAddrLen
_CItpSccpGttGtaAddrLen_Object = MibTableColumn
cItpSccpGttGtaAddrLen = _CItpSccpGttGtaAddrLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 7),
    _CItpSccpGttGtaAddrLen_Type()
)
cItpSccpGttGtaAddrLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddrLen.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddrLen.setDescription("The number of hex digits in the Global Title Address of the Called Party Address (CDPA). This object is deprecated so as to allow a GTA address length equal to zero.")
_CItpSccpGttGtaSelName_Type = CItpSccpGttSelName
_CItpSccpGttGtaSelName_Object = MibTableColumn
cItpSccpGttGtaSelName = _CItpSccpGttGtaSelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 8),
    _CItpSccpGttGtaSelName_Type()
)
cItpSccpGttGtaSelName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaSelName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaSelName.setDescription("The Global Title Address selector name from cItpSccpGttSelTable.")
_CItpSccpGttGtaResType_Type = CItpSccpGttGtaResType
_CItpSccpGttGtaResType_Object = MibTableColumn
cItpSccpGttGtaResType = _CItpSccpGttGtaResType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 9),
    _CItpSccpGttGtaResType_Type()
)
cItpSccpGttGtaResType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaResType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaResType.setDescription("The SCCP Global Title Translation result type.")
_CItpSccpGttGtaResPc_Type = CItpTcPointCode
_CItpSccpGttGtaResPc_Object = MibTableColumn
cItpSccpGttGtaResPc = _CItpSccpGttGtaResPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 10),
    _CItpSccpGttGtaResPc_Type()
)
cItpSccpGttGtaResPc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaResPc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaResPc.setDescription("When the GTA translates to a point code, it has a valid point code and cItpSccpGttGtaResType is 'pc'. Otherwise it is zero.")
_CItpSccpGttGtaResMap_Type = CItpTcPointCode
_CItpSccpGttGtaResMap_Object = MibTableColumn
cItpSccpGttGtaResMap = _CItpSccpGttGtaResMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 11),
    _CItpSccpGttGtaResMap_Type()
)
cItpSccpGttGtaResMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaResMap.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaResMap.setDescription("When the GTA translates to a point code and an optional ssn, it has a valid point code and cItpSccpGttGtaResType is 'pcssn'. Otherwise it is zero.")
_CItpSccpGttGtaResAppGroup_Type = CItpSccpGttAppName
_CItpSccpGttGtaResAppGroup_Object = MibTableColumn
cItpSccpGttGtaResAppGroup = _CItpSccpGttGtaResAppGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 12),
    _CItpSccpGttGtaResAppGroup_Type()
)
cItpSccpGttGtaResAppGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaResAppGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaResAppGroup.setDescription("When the GTA translates to an application group, it has a valid application group name and cItpSccpGttGtaResType is 'app'.")
_CItpSccpGttGtaTTorSSN_Type = CItpTcTranslationType
_CItpSccpGttGtaTTorSSN_Object = MibTableColumn
cItpSccpGttGtaTTorSSN = _CItpSccpGttGtaTTorSSN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 13),
    _CItpSccpGttGtaTTorSSN_Type()
)
cItpSccpGttGtaTTorSSN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaTTorSSN.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaTTorSSN.setDescription("When this object is 'tt', the object cItpSccpGttGtaTTorSSNvalue specifies the SCCP GTT Translation Type (TT). When this object is 'ssn', the object cItpSccpGttGtaTTorSSNvalue specifies the SCCP SubSystem Number (SSN).")
_CItpSccpGttGtaRoutingInd_Type = CItpSccpGttRoutingInd
_CItpSccpGttGtaRoutingInd_Object = MibTableColumn
cItpSccpGttGtaRoutingInd = _CItpSccpGttGtaRoutingInd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 14),
    _CItpSccpGttGtaRoutingInd_Type()
)
cItpSccpGttGtaRoutingInd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaRoutingInd.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaRoutingInd.setDescription("The SCCP GTT GTA specifies the routing indicator. When cItpSccpGttGtaResType is 'pc' or 'pcssn', this object has a valid routing indicator. When cItpSccpGttGtaResType is 'app' or 'as', the routing indicator is not applicable.")
_CItpSccpGttGtaQOS_Type = CItpSccpGttQOS
_CItpSccpGttGtaQOS_Object = MibTableColumn
cItpSccpGttGtaQOS = _CItpSccpGttGtaQOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 15),
    _CItpSccpGttGtaQOS_Type()
)
cItpSccpGttGtaQOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaQOS.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaQOS.setDescription("The SCCP GTT GTA specifies the QOS.")
_CItpSccpGttGtaAddrDispZB_Type = CItpTcGtaDisplayZB
_CItpSccpGttGtaAddrDispZB_Object = MibTableColumn
cItpSccpGttGtaAddrDispZB = _CItpSccpGttGtaAddrDispZB_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 16),
    _CItpSccpGttGtaAddrDispZB_Type()
)
cItpSccpGttGtaAddrDispZB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddrDispZB.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddrDispZB.setDescription("The ASCII display string of Global Title Address of 15 hex digits of the Called Party Address (CDPA). A zero length string specifies a default GTA value for the selector.")
_CItpSccpGttGtaAddrLenZB_Type = CItpSccpGttGtaAddrLenZB
_CItpSccpGttGtaAddrLenZB_Object = MibTableColumn
cItpSccpGttGtaAddrLenZB = _CItpSccpGttGtaAddrLenZB_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 17),
    _CItpSccpGttGtaAddrLenZB_Type()
)
cItpSccpGttGtaAddrLenZB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddrLenZB.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAddrLenZB.setDescription("The number of hex digits in the Global Title Address of the Called Party Address (CDPA). For a default GTA, the address length is zero.")
_CItpSccpGttGtaAsName_Type = CItpTcXuaName
_CItpSccpGttGtaAsName_Object = MibTableColumn
cItpSccpGttGtaAsName = _CItpSccpGttGtaAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 18),
    _CItpSccpGttGtaAsName_Type()
)
cItpSccpGttGtaAsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAsName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaAsName.setDescription("The Application Server (AS) name specified by the GTA. It is valid only when cItpSccpGttGtaResType is 'as'. Otherwise it is a zero length string.")


class _CItpSccpGttGtaTTorSSNvalue_Type(Unsigned32):
    """Custom type cItpSccpGttGtaTTorSSNvalue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CItpSccpGttGtaTTorSSNvalue_Type.__name__ = "Unsigned32"
_CItpSccpGttGtaTTorSSNvalue_Object = MibTableColumn
cItpSccpGttGtaTTorSSNvalue = _CItpSccpGttGtaTTorSSNvalue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 5, 1, 1, 19),
    _CItpSccpGttGtaTTorSSNvalue_Type()
)
cItpSccpGttGtaTTorSSNvalue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttGtaTTorSSNvalue.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaTTorSSNvalue.setDescription("This object specifies SCCP GTT Translation Type (TT) value when cItpSccpGttGtaTTorSSN is 'tt'. It specifies SCCP SubSystem Number (SSN) value when cItpSccpGttGtaTTorSSN is 'ssn'. A zero value specifies that the TT or the SSN is not applicable for this GTA entry.")
_CItpSccpGttApp_ObjectIdentity = ObjectIdentity
cItpSccpGttApp = _CItpSccpGttApp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6)
)
_CItpSccpGttAppTable_Object = MibTable
cItpSccpGttAppTable = _CItpSccpGttAppTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cItpSccpGttAppTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppTable.setDescription("A table of SCCP GTT Application Group Table entries.")
_CItpSccpGttAppTableEntry_Object = MibTableRow
cItpSccpGttAppTableEntry = _CItpSccpGttAppTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1)
)
cItpSccpGttAppTableEntry.setIndexNames(
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttAppName"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttAppCost"),
)
if mibBuilder.loadTexts:
    cItpSccpGttAppTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppTableEntry.setDescription("A list of SCCP GTT Application Group attributes.")
_CItpSccpGttAppName_Type = CItpSccpGttAppName
_CItpSccpGttAppName_Object = MibTableColumn
cItpSccpGttAppName = _CItpSccpGttAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1, 1),
    _CItpSccpGttAppName_Type()
)
cItpSccpGttAppName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttAppName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppName.setDescription("The GTT Application Group name.")
_CItpSccpGttAppCost_Type = CItpSccpGttAppCost
_CItpSccpGttAppCost_Object = MibTableColumn
cItpSccpGttAppCost = _CItpSccpGttAppCost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1, 2),
    _CItpSccpGttAppCost_Type()
)
cItpSccpGttAppCost.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttAppCost.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppCost.setDescription("The cost for the item in the GTT Application Group.")
_CItpSccpGttAppType_Type = CItpSccpGttAppType
_CItpSccpGttAppType_Object = MibTableColumn
cItpSccpGttAppType = _CItpSccpGttAppType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1, 3),
    _CItpSccpGttAppType_Type()
)
cItpSccpGttAppType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppType.setDescription("The type of the item in the GTT Application Group.")
_CItpSccpGttAppPc_Type = CItpTcPointCode
_CItpSccpGttAppPc_Object = MibTableColumn
cItpSccpGttAppPc = _CItpSccpGttAppPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1, 4),
    _CItpSccpGttAppPc_Type()
)
cItpSccpGttAppPc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppPc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppPc.setDescription("The point code specified by the item in the GTT Application Group.")
_CItpSccpGttAppSsn_Type = CItpTcSubSystemNumber
_CItpSccpGttAppSsn_Object = MibTableColumn
cItpSccpGttAppSsn = _CItpSccpGttAppSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1, 5),
    _CItpSccpGttAppSsn_Type()
)
cItpSccpGttAppSsn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppSsn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppSsn.setDescription("The subsystem number (SSN) specified by the item in the GTT Application Group. It is valid only when cItpSccpGttAppItemType is 'pcssn'. Otherwise it is zero.")
_CItpSccpGttAppRi_Type = CItpSccpGttRoutingInd
_CItpSccpGttAppRi_Object = MibTableColumn
cItpSccpGttAppRi = _CItpSccpGttAppRi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1, 6),
    _CItpSccpGttAppRi_Type()
)
cItpSccpGttAppRi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppRi.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppRi.setDescription("The routing indicator (RI) specified by the item in the GTT Application Group.")
_CItpSccpGttAppMult_Type = CItpSccpGttMultInd
_CItpSccpGttAppMult_Object = MibTableColumn
cItpSccpGttAppMult = _CItpSccpGttAppMult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1, 7),
    _CItpSccpGttAppMult_Type()
)
cItpSccpGttAppMult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppMult.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppMult.setDescription("The multiplicity of the GTT Application Group.")


class _CItpSccpGttAppRefCount_Type(Unsigned32):
    """Custom type cItpSccpGttAppRefCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CItpSccpGttAppRefCount_Type.__name__ = "Unsigned32"
_CItpSccpGttAppRefCount_Object = MibTableColumn
cItpSccpGttAppRefCount = _CItpSccpGttAppRefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 6, 1, 1, 8),
    _CItpSccpGttAppRefCount_Type()
)
cItpSccpGttAppRefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppRefCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppRefCount.setDescription("The reference count for the GTT Application Group.")
_CItpSccpGttAppGr_ObjectIdentity = ObjectIdentity
cItpSccpGttAppGr = _CItpSccpGttAppGr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7)
)
_CItpSccpGttAppGrTable_Object = MibTable
cItpSccpGttAppGrTable = _CItpSccpGttAppGrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cItpSccpGttAppGrTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrTable.setDescription("A table of SCCP GTT Application Group Table entries.")
_CItpSccpGttAppGrTableEntry_Object = MibTableRow
cItpSccpGttAppGrTableEntry = _CItpSccpGttAppGrTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1)
)
cItpSccpGttAppGrTableEntry.setIndexNames(
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrName"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrCost"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrEntNum"),
)
if mibBuilder.loadTexts:
    cItpSccpGttAppGrTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrTableEntry.setDescription("A list of SCCP GTT Application Group attributes.")
_CItpSccpGttAppGrName_Type = CItpSccpGttAppName
_CItpSccpGttAppGrName_Object = MibTableColumn
cItpSccpGttAppGrName = _CItpSccpGttAppGrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 1),
    _CItpSccpGttAppGrName_Type()
)
cItpSccpGttAppGrName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrName.setDescription("The GTT Application Group name.")
_CItpSccpGttAppGrCost_Type = CItpSccpGttAppCost
_CItpSccpGttAppGrCost_Object = MibTableColumn
cItpSccpGttAppGrCost = _CItpSccpGttAppGrCost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 2),
    _CItpSccpGttAppGrCost_Type()
)
cItpSccpGttAppGrCost.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrCost.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrCost.setDescription("The cost for the item in the GTT Application Group.")


class _CItpSccpGttAppGrEntNum_Type(Unsigned32):
    """Custom type cItpSccpGttAppGrEntNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CItpSccpGttAppGrEntNum_Type.__name__ = "Unsigned32"
_CItpSccpGttAppGrEntNum_Object = MibTableColumn
cItpSccpGttAppGrEntNum = _CItpSccpGttAppGrEntNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 3),
    _CItpSccpGttAppGrEntNum_Type()
)
cItpSccpGttAppGrEntNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrEntNum.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrEntNum.setDescription("The entry number for the same cost for the item in the GTT Application Group.")
_CItpSccpGttAppGrType_Type = CItpSccpGttAppType
_CItpSccpGttAppGrType_Object = MibTableColumn
cItpSccpGttAppGrType = _CItpSccpGttAppGrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 4),
    _CItpSccpGttAppGrType_Type()
)
cItpSccpGttAppGrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrType.setDescription("The type of the item in the GTT Application Group.")
_CItpSccpGttAppGrPc_Type = CItpTcPointCode
_CItpSccpGttAppGrPc_Object = MibTableColumn
cItpSccpGttAppGrPc = _CItpSccpGttAppGrPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 5),
    _CItpSccpGttAppGrPc_Type()
)
cItpSccpGttAppGrPc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrPc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrPc.setDescription("The point code specified by the item in the GTT Application Group.")
_CItpSccpGttAppGrSsn_Type = CItpTcSubSystemNumber
_CItpSccpGttAppGrSsn_Object = MibTableColumn
cItpSccpGttAppGrSsn = _CItpSccpGttAppGrSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 6),
    _CItpSccpGttAppGrSsn_Type()
)
cItpSccpGttAppGrSsn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrSsn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrSsn.setDescription("The subsystem number (SSN) specified by the item in the GTT Application Group. It is valid only when cItpSccpGttAppItemType is 'pcssn'. Otherwise it is zero.")
_CItpSccpGttAppGrRi_Type = CItpSccpGttRoutingInd
_CItpSccpGttAppGrRi_Object = MibTableColumn
cItpSccpGttAppGrRi = _CItpSccpGttAppGrRi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 7),
    _CItpSccpGttAppGrRi_Type()
)
cItpSccpGttAppGrRi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrRi.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrRi.setDescription("The routing indicator (RI) specified by the item in the GTT Application Group.")
_CItpSccpGttAppGrMult_Type = CItpSccpGttMultInd
_CItpSccpGttAppGrMult_Object = MibTableColumn
cItpSccpGttAppGrMult = _CItpSccpGttAppGrMult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 8),
    _CItpSccpGttAppGrMult_Type()
)
cItpSccpGttAppGrMult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrMult.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrMult.setDescription("The multiplicity of the GTT Application Group.")


class _CItpSccpGttAppGrRefCount_Type(Unsigned32):
    """Custom type cItpSccpGttAppGrRefCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CItpSccpGttAppGrRefCount_Type.__name__ = "Unsigned32"
_CItpSccpGttAppGrRefCount_Object = MibTableColumn
cItpSccpGttAppGrRefCount = _CItpSccpGttAppGrRefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 9),
    _CItpSccpGttAppGrRefCount_Type()
)
cItpSccpGttAppGrRefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrRefCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrRefCount.setDescription("The reference count for the GTT Application Group.")
_CItpSccpGttAppGrAsName_Type = CItpTcXuaName
_CItpSccpGttAppGrAsName_Object = MibTableColumn
cItpSccpGttAppGrAsName = _CItpSccpGttAppGrAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 10),
    _CItpSccpGttAppGrAsName_Type()
)
cItpSccpGttAppGrAsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrAsName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrAsName.setDescription("The Application Server (AS) name specified by the item in the GTT Application Group. It is valid only when cItpSccpGttAppGrItemType is 'as'. Otherwise it is a zero length string.")
_CItpSccpGttAppGrNewSsn_Type = CItpTcSubSystemNumber
_CItpSccpGttAppGrNewSsn_Object = MibTableColumn
cItpSccpGttAppGrNewSsn = _CItpSccpGttAppGrNewSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 11),
    _CItpSccpGttAppGrNewSsn_Type()
)
cItpSccpGttAppGrNewSsn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrNewSsn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrNewSsn.setDescription("The new subsystem number (SSN) specified by the item in the GTT Application Group. It is valid only when cItpSccpGttAppGrItemType is 'as'. Otherwise it is zero.")
_CItpSccpGttAppGrNumUsed_Type = Counter32
_CItpSccpGttAppGrNumUsed_Object = MibTableColumn
cItpSccpGttAppGrNumUsed = _CItpSccpGttAppGrNumUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 7, 1, 1, 12),
    _CItpSccpGttAppGrNumUsed_Type()
)
cItpSccpGttAppGrNumUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrNumUsed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrNumUsed.setDescription("The number of times this item in the GTT Application Group is used successfully.")
_CItpSccpGttPref_ObjectIdentity = ObjectIdentity
cItpSccpGttPref = _CItpSccpGttPref_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8)
)
_CItpSccpGttPrefTable_Object = MibTable
cItpSccpGttPrefTable = _CItpSccpGttPrefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cItpSccpGttPrefTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefTable.setDescription("A table of SCCP GTT Prefix Conversion Table entries. When a packet with GTA is received, it may need global title translation depending on Translation Type (TT), Numbering Plan (NP), Network Address Indicator (NAI) and Global Title Indicator (GTI) present in the packet. To perform the translation a selector (cItpSccpGttSelTable) corresponding to TT, NP, NAI and GTI is used. The selector also specifies prefix conversion of the GTA before (pre) performing the global title translation or after (post) performing the global title translation. A selector can specify any or both (pre and post) prefix conversion tables. The prefix conversion involves matching of GTA digits in the cItpSccpGttPrefInAddr and then replacing those digits with the digits in cItpSccpGttPrefOutAddr.")
_CItpSccpGttPrefTableEntry_Object = MibTableRow
cItpSccpGttPrefTableEntry = _CItpSccpGttPrefTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1, 1)
)
cItpSccpGttPrefTableEntry.setIndexNames(
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefName"),
    (0, "CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefInAddr"),
)
if mibBuilder.loadTexts:
    cItpSccpGttPrefTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefTableEntry.setDescription("A list of SCCP GTT Prefix Conversion attributes.")
_CItpSccpGttPrefName_Type = CItpSccpGttPrefName
_CItpSccpGttPrefName_Object = MibTableColumn
cItpSccpGttPrefName = _CItpSccpGttPrefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1, 1, 1),
    _CItpSccpGttPrefName_Type()
)
cItpSccpGttPrefName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttPrefName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefName.setDescription("The GTT Prefix Conversion table name.")
_CItpSccpGttPrefInAddr_Type = CItpTcGtaAddr
_CItpSccpGttPrefInAddr_Object = MibTableColumn
cItpSccpGttPrefInAddr = _CItpSccpGttPrefInAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1, 1, 2),
    _CItpSccpGttPrefInAddr_Type()
)
cItpSccpGttPrefInAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpSccpGttPrefInAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefInAddr.setDescription("If the GTA of the Called Party Address (CDPA) matches the digits in this object, then the prefix conversion is performed.")
_CItpSccpGttPrefOutAddr_Type = CItpTcGtaAddr
_CItpSccpGttPrefOutAddr_Object = MibTableColumn
cItpSccpGttPrefOutAddr = _CItpSccpGttPrefOutAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1, 1, 3),
    _CItpSccpGttPrefOutAddr_Type()
)
cItpSccpGttPrefOutAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttPrefOutAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefOutAddr.setDescription("If the GTA of the Called Party Address (CDPA) matches the digits in cItpSccpGttPrefInAddr then this object is used in the prefix conversion.")
_CItpSccpGttPrefTblNAI_Type = CItpTcNAI
_CItpSccpGttPrefTblNAI_Object = MibTableColumn
cItpSccpGttPrefTblNAI = _CItpSccpGttPrefTblNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1, 1, 4),
    _CItpSccpGttPrefTblNAI_Type()
)
cItpSccpGttPrefTblNAI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttPrefTblNAI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefTblNAI.setDescription("Nature of Address Indicator (NAI) for the Prefix Conversion Table.")
_CItpSccpGttPrefTblNP_Type = CItpTcNumberingPlan
_CItpSccpGttPrefTblNP_Object = MibTableColumn
cItpSccpGttPrefTblNP = _CItpSccpGttPrefTblNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1, 1, 5),
    _CItpSccpGttPrefTblNP_Type()
)
cItpSccpGttPrefTblNP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttPrefTblNP.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefTblNP.setDescription("Numbering Plan (NP) for the Prefix Conversion Table.")
_CItpSccpGttPrefItemNAI_Type = CItpTcNAI
_CItpSccpGttPrefItemNAI_Object = MibTableColumn
cItpSccpGttPrefItemNAI = _CItpSccpGttPrefItemNAI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1, 1, 6),
    _CItpSccpGttPrefItemNAI_Type()
)
cItpSccpGttPrefItemNAI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttPrefItemNAI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefItemNAI.setDescription("Nature of Address Indicator (NAI) for the deprecated item in this Prefix Conversion Table.")
_CItpSccpGttPrefItemNP_Type = CItpTcNumberingPlan
_CItpSccpGttPrefItemNP_Object = MibTableColumn
cItpSccpGttPrefItemNP = _CItpSccpGttPrefItemNP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 1, 8, 1, 1, 7),
    _CItpSccpGttPrefItemNP_Type()
)
cItpSccpGttPrefItemNP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpSccpGttPrefItemNP.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefItemNP.setDescription("Numbering Plan (NP) for the deprecateditem in this Prefix Conversion Table.")
_CItpSccpConformance_ObjectIdentity = ObjectIdentity
cItpSccpConformance = _CItpSccpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2)
)
_CItpSccpMIBCompliances_ObjectIdentity = ObjectIdentity
cItpSccpMIBCompliances = _CItpSccpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 1)
)
_CItpSccpMIBGroups_ObjectIdentity = ObjectIdentity
cItpSccpMIBGroups = _CItpSccpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2)
)

# Managed Objects groups

cItpSccpScalarsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 1)
)
cItpSccpScalarsGroup.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpTotalMsgs"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpLocalMsgs"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpTotalGttMsgs"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpUDTMsgsSent"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpUDTSMsgsSent"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpUDTMsgsRcvd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpUDTSMsgsRcvd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpXUDTMsgsSent"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpXUDTSMsgsSent"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpXUDTMsgsRcvd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpXUDTSMsgsRcvd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpLUDTMsgsSent"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpLUDTSMsgsSent"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpLUDTMsgsRcvd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpLUDTSMsgsRcvd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpCrToMtp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpCrefToMtp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpCrFromMtp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpCrefFromMtp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpRsrToMtp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpRsrFromMtp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpErrToMtp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpErrFromMtp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpCpcConfigLastChanged"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpMapConfigLastChanged"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpSelConfigLastChanged"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGtaConfigLastChanged"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpAppConfigLastChanged"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapStateNotifEnabled"))
)
if mibBuilder.loadTexts:
    cItpSccpScalarsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpScalarsGroup.setDescription("SCCP main objects.")

cItpSccpGttConPcGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 2)
)
cItpSccpGttConPcGroup.setObjects(
    ("CISCO-ITP-SCCP-MIB", "cItpSccpGttConPcRefCount")
)
if mibBuilder.loadTexts:
    cItpSccpGttConPcGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttConPcGroup.setDescription("SCCP Concerned Point Code objects.")

cItpSccpGttMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 3)
)
cItpSccpGttMapGroup.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapDisplayPC"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapDisplaySS"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapType"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapPcStatus"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapSsStatus"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapMultInd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapBackupPc"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapBackupSsn"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapConPcList"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapReRouteOnCong"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapAdjacent"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapLastSsUsed"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapUsed"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapAltUsed"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapSccpUnavail"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapPcUnavail"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapSsUnavail"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapPcCongested"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapSsCongested"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapMtp3Fail"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapRefCount"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapCongStatus"))
)
if mibBuilder.loadTexts:
    cItpSccpGttMapGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttMapGroup.setDescription("SCCP GTT Mated Application objects.")

cItpSccpGttSelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 4)
)
cItpSccpGttSelGroup.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelNumPerf"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelNotFound"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelQOS"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelRefCount"))
)
if mibBuilder.loadTexts:
    cItpSccpGttSelGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelGroup.setDescription("SCCP GTT Selector objects.")

cItpSccpGttGtaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 5)
)
cItpSccpGttGtaGroup.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAddrDisp"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAddrLen"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaSelName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResType"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResPc"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResMap"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResAppGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaTTorSSN"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaRoutingInd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaQOS"))
)
if mibBuilder.loadTexts:
    cItpSccpGttGtaGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaGroup.setDescription("SCCP GTT Global Title Address objects.")

cItpSccpGttAppGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 6)
)
cItpSccpGttAppGroup.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppType"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppPc"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppSsn"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppRi"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppMult"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppRefCount"))
)
if mibBuilder.loadTexts:
    cItpSccpGttAppGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGroup.setDescription("SCCP GTT Application Group objects.")

cItpSccpConfigStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 8)
)
cItpSccpConfigStatusGroup.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpPrefConfigLastChanged"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttConfigLoad"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttConfigLoadStatus"))
)
if mibBuilder.loadTexts:
    cItpSccpConfigStatusGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpConfigStatusGroup.setDescription("Objects to provide information on configuration status and time when changes where made to the SCCP configuration.")

cItpSccpGttSelGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 9)
)
cItpSccpGttSelGroupRev1.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelNumPerf"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelNotFound"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelQOS"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelRefCount"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttPrePrefConv"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttPostPrefConv"))
)
if mibBuilder.loadTexts:
    cItpSccpGttSelGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttSelGroupRev1.setDescription("SCCP GTT Selector objects.")

cItpSccpGttGtaGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 10)
)
cItpSccpGttGtaGroupRev1.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaSelName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResType"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResPc"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResMap"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResAppGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaTTorSSN"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaRoutingInd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaQOS"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAddrDispZB"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAddrLenZB"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAsName"))
)
if mibBuilder.loadTexts:
    cItpSccpGttGtaGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaGroupRev1.setDescription("SCCP GTT Global Title Address objects.")

cItpSccpGttAppGrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 11)
)
cItpSccpGttAppGrGroup.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrType"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrPc"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrSsn"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrRi"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrMult"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrRefCount"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrAsName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrNewSsn"))
)
if mibBuilder.loadTexts:
    cItpSccpGttAppGrGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrGroup.setDescription("SCCP GTT Application Group objects.")

cItpSccpGttPrefGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 12)
)
cItpSccpGttPrefGroup.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefOutAddr"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefTblNAI"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefTblNP"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefItemNAI"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefItemNP"))
)
if mibBuilder.loadTexts:
    cItpSccpGttPrefGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttPrefGroup.setDescription("SCCP GTT Prefix Conversion Table objects.")

cItpSccpGttGtaGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 13)
)
cItpSccpGttGtaGroupRev2.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaSelName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResType"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResPc"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResMap"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaResAppGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaTTorSSN"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaRoutingInd"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaQOS"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAddrDispZB"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAddrLenZB"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaAsName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaTTorSSNvalue"))
)
if mibBuilder.loadTexts:
    cItpSccpGttGtaGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttGtaGroupRev2.setDescription("SCCP GTT Global Title Address objects.")

cItpSccpGttAppGrGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 14)
)
cItpSccpGttAppGrGroupRev2.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrType"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrPc"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrSsn"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrRi"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrMult"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrRefCount"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrAsName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrNewSsn"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrNumUsed"))
)
if mibBuilder.loadTexts:
    cItpSccpGttAppGrGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpSccpGttAppGrGroupRev2.setDescription("SCCP GTT Application Group objects.")


# Notification objects

cItpSccpGttMapStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 0, 0, 1)
)
cItpSccpGttMapStateChange.setObjects(
      *(("CISCO-ITP-SP-MIB", "cItpSpCLLICode"),
        ("CISCO-ITP-SP-MIB", "cItpSpDisplayName"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapDisplayPC"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapDisplaySS"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapSsStatus"))
)
if mibBuilder.loadTexts:
    cItpSccpGttMapStateChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpSccpGttMapStateChange.setDescription("The notification generated when a mated application subsystem changes to a new state. The value of cItpSccpGttMapSsStatus indicates the new state for the subsystem.")


# Notifications groups

cItpSccpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 2, 7)
)
cItpSccpNotificationsGroup.setObjects(
    ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapStateChange")
)
if mibBuilder.loadTexts:
    cItpSccpNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpSccpNotificationsGroup.setDescription("SCCP notification objects.")


# Agent capabilities


# Module compliance

cItpSccpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 1, 1)
)
cItpSccpMIBCompliance.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpScalarsGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttConPcGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cItpSccpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpSccpMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco SP MIB")

cItpSccpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 1, 2)
)
cItpSccpMIBComplianceRev1.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpScalarsGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttConPcGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpNotificationsGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpConfigStatusGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelGroupRev1"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaGroupRev1"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefGroup"))
)
if mibBuilder.loadTexts:
    cItpSccpMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpSccpMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco SP MIB")

cItpSccpMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 233, 2, 1, 3)
)
cItpSccpMIBComplianceRev2.setObjects(
      *(("CISCO-ITP-SCCP-MIB", "cItpSccpScalarsGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttConPcGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttMapGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpNotificationsGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpConfigStatusGroup"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttSelGroupRev1"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttGtaGroupRev2"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttAppGrGroupRev2"),
        ("CISCO-ITP-SCCP-MIB", "cItpSccpGttPrefGroup"))
)
if mibBuilder.loadTexts:
    cItpSccpMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpSccpMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco SP MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-SCCP-MIB",
    **{"CItpSccpConPcListName": CItpSccpConPcListName,
       "CItpSccpGttSelName": CItpSccpGttSelName,
       "CItpSccpGttAppName": CItpSccpGttAppName,
       "CItpSccpGttPrefName": CItpSccpGttPrefName,
       "CItpSccpGttDisplaySS": CItpSccpGttDisplaySS,
       "CItpSccpGttAppCost": CItpSccpGttAppCost,
       "CItpSccpGttAppType": CItpSccpGttAppType,
       "CItpSccpGttGtaAddrLen": CItpSccpGttGtaAddrLen,
       "CItpSccpGttGtaAddrLenZB": CItpSccpGttGtaAddrLenZB,
       "CItpSccpGttMapType": CItpSccpGttMapType,
       "CItpSccpGttGtaResType": CItpSccpGttGtaResType,
       "CItpSccpGttRoutingInd": CItpSccpGttRoutingInd,
       "CItpSccpGttMapPcStatus": CItpSccpGttMapPcStatus,
       "CItpSccpGttMapSsStatus": CItpSccpGttMapSsStatus,
       "CItpSccpGttMultInd": CItpSccpGttMultInd,
       "CItpSccpGttMapCongStatus": CItpSccpGttMapCongStatus,
       "CItpSccpGttTransType": CItpSccpGttTransType,
       "CItpSccpGttQOS": CItpSccpGttQOS,
       "CItpSccpGttGlobalTitleInd": CItpSccpGttGlobalTitleInd,
       "ciscoItpSccpMIB": ciscoItpSccpMIB,
       "cItpSccpMIBNotifs": cItpSccpMIBNotifs,
       "cItpSccpNotifications": cItpSccpNotifications,
       "cItpSccpGttMapStateChange": cItpSccpGttMapStateChange,
       "cItpSccpMIBObjects": cItpSccpMIBObjects,
       "cItpSccpScalars": cItpSccpScalars,
       "cItpSccpTotalMsgs": cItpSccpTotalMsgs,
       "cItpSccpLocalMsgs": cItpSccpLocalMsgs,
       "cItpSccpTotalGttMsgs": cItpSccpTotalGttMsgs,
       "cItpSccpUDTMsgsSent": cItpSccpUDTMsgsSent,
       "cItpSccpUDTSMsgsSent": cItpSccpUDTSMsgsSent,
       "cItpSccpUDTMsgsRcvd": cItpSccpUDTMsgsRcvd,
       "cItpSccpUDTSMsgsRcvd": cItpSccpUDTSMsgsRcvd,
       "cItpSccpXUDTMsgsSent": cItpSccpXUDTMsgsSent,
       "cItpSccpXUDTSMsgsSent": cItpSccpXUDTSMsgsSent,
       "cItpSccpXUDTMsgsRcvd": cItpSccpXUDTMsgsRcvd,
       "cItpSccpXUDTSMsgsRcvd": cItpSccpXUDTSMsgsRcvd,
       "cItpSccpLUDTMsgsSent": cItpSccpLUDTMsgsSent,
       "cItpSccpLUDTSMsgsSent": cItpSccpLUDTSMsgsSent,
       "cItpSccpLUDTMsgsRcvd": cItpSccpLUDTMsgsRcvd,
       "cItpSccpLUDTSMsgsRcvd": cItpSccpLUDTSMsgsRcvd,
       "cItpSccpCrToMtp": cItpSccpCrToMtp,
       "cItpSccpCrefToMtp": cItpSccpCrefToMtp,
       "cItpSccpCrFromMtp": cItpSccpCrFromMtp,
       "cItpSccpCrefFromMtp": cItpSccpCrefFromMtp,
       "cItpSccpRsrToMtp": cItpSccpRsrToMtp,
       "cItpSccpRsrFromMtp": cItpSccpRsrFromMtp,
       "cItpSccpErrToMtp": cItpSccpErrToMtp,
       "cItpSccpErrFromMtp": cItpSccpErrFromMtp,
       "cItpSccpCpcConfigLastChanged": cItpSccpCpcConfigLastChanged,
       "cItpSccpMapConfigLastChanged": cItpSccpMapConfigLastChanged,
       "cItpSccpSelConfigLastChanged": cItpSccpSelConfigLastChanged,
       "cItpSccpGtaConfigLastChanged": cItpSccpGtaConfigLastChanged,
       "cItpSccpAppConfigLastChanged": cItpSccpAppConfigLastChanged,
       "cItpSccpGttMapStateNotifEnabled": cItpSccpGttMapStateNotifEnabled,
       "cItpSccpPrefConfigLastChanged": cItpSccpPrefConfigLastChanged,
       "cItpSccpGttConfigLoad": cItpSccpGttConfigLoad,
       "cItpSccpGttConfigLoadStatus": cItpSccpGttConfigLoadStatus,
       "cItpSccpGttConPc": cItpSccpGttConPc,
       "cItpSccpGttConPcTable": cItpSccpGttConPcTable,
       "cItpSccpGttConPcTableEntry": cItpSccpGttConPcTableEntry,
       "cItpSccpGttConPcListName": cItpSccpGttConPcListName,
       "cItpSccpGttConPointCode": cItpSccpGttConPointCode,
       "cItpSccpGttConPcRefCount": cItpSccpGttConPcRefCount,
       "cItpSccpGttMap": cItpSccpGttMap,
       "cItpSccpGttMapTable": cItpSccpGttMapTable,
       "cItpSccpGttMapTableEntry": cItpSccpGttMapTableEntry,
       "cItpSccpGttMapPc": cItpSccpGttMapPc,
       "cItpSccpGttMapSsn": cItpSccpGttMapSsn,
       "cItpSccpGttMapDisplayPC": cItpSccpGttMapDisplayPC,
       "cItpSccpGttMapDisplaySS": cItpSccpGttMapDisplaySS,
       "cItpSccpGttMapType": cItpSccpGttMapType,
       "cItpSccpGttMapPcStatus": cItpSccpGttMapPcStatus,
       "cItpSccpGttMapSsStatus": cItpSccpGttMapSsStatus,
       "cItpSccpGttMapMultInd": cItpSccpGttMapMultInd,
       "cItpSccpGttMapBackupPc": cItpSccpGttMapBackupPc,
       "cItpSccpGttMapBackupSsn": cItpSccpGttMapBackupSsn,
       "cItpSccpGttMapConPcList": cItpSccpGttMapConPcList,
       "cItpSccpGttMapReRouteOnCong": cItpSccpGttMapReRouteOnCong,
       "cItpSccpGttMapAdjacent": cItpSccpGttMapAdjacent,
       "cItpSccpGttMapLastSsUsed": cItpSccpGttMapLastSsUsed,
       "cItpSccpGttMapUsed": cItpSccpGttMapUsed,
       "cItpSccpGttMapAltUsed": cItpSccpGttMapAltUsed,
       "cItpSccpGttMapSccpUnavail": cItpSccpGttMapSccpUnavail,
       "cItpSccpGttMapPcUnavail": cItpSccpGttMapPcUnavail,
       "cItpSccpGttMapSsUnavail": cItpSccpGttMapSsUnavail,
       "cItpSccpGttMapPcCongested": cItpSccpGttMapPcCongested,
       "cItpSccpGttMapSsCongested": cItpSccpGttMapSsCongested,
       "cItpSccpGttMapMtp3Fail": cItpSccpGttMapMtp3Fail,
       "cItpSccpGttMapRefCount": cItpSccpGttMapRefCount,
       "cItpSccpGttMapCongStatus": cItpSccpGttMapCongStatus,
       "cItpSccpGttSel": cItpSccpGttSel,
       "cItpSccpGttSelTable": cItpSccpGttSelTable,
       "cItpSccpGttSelTableEntry": cItpSccpGttSelTableEntry,
       "cItpSccpGttSelTT": cItpSccpGttSelTT,
       "cItpSccpGttSelNAI": cItpSccpGttSelNAI,
       "cItpSccpGttSelNP": cItpSccpGttSelNP,
       "cItpSccpGttSelGTI": cItpSccpGttSelGTI,
       "cItpSccpGttSelName": cItpSccpGttSelName,
       "cItpSccpGttSelNumPerf": cItpSccpGttSelNumPerf,
       "cItpSccpGttSelNotFound": cItpSccpGttSelNotFound,
       "cItpSccpGttSelQOS": cItpSccpGttSelQOS,
       "cItpSccpGttSelRefCount": cItpSccpGttSelRefCount,
       "cItpSccpGttPrePrefConv": cItpSccpGttPrePrefConv,
       "cItpSccpGttPostPrefConv": cItpSccpGttPostPrefConv,
       "cItpSccpGttGta": cItpSccpGttGta,
       "cItpSccpGttGtaTable": cItpSccpGttGtaTable,
       "cItpSccpGttGtaTableEntry": cItpSccpGttGtaTableEntry,
       "cItpSccpGttGtaTT": cItpSccpGttGtaTT,
       "cItpSccpGttGtaNAI": cItpSccpGttGtaNAI,
       "cItpSccpGttGtaNP": cItpSccpGttGtaNP,
       "cItpSccpGttGtaGTI": cItpSccpGttGtaGTI,
       "cItpSccpGttGtaAddr": cItpSccpGttGtaAddr,
       "cItpSccpGttGtaAddrDisp": cItpSccpGttGtaAddrDisp,
       "cItpSccpGttGtaAddrLen": cItpSccpGttGtaAddrLen,
       "cItpSccpGttGtaSelName": cItpSccpGttGtaSelName,
       "cItpSccpGttGtaResType": cItpSccpGttGtaResType,
       "cItpSccpGttGtaResPc": cItpSccpGttGtaResPc,
       "cItpSccpGttGtaResMap": cItpSccpGttGtaResMap,
       "cItpSccpGttGtaResAppGroup": cItpSccpGttGtaResAppGroup,
       "cItpSccpGttGtaTTorSSN": cItpSccpGttGtaTTorSSN,
       "cItpSccpGttGtaRoutingInd": cItpSccpGttGtaRoutingInd,
       "cItpSccpGttGtaQOS": cItpSccpGttGtaQOS,
       "cItpSccpGttGtaAddrDispZB": cItpSccpGttGtaAddrDispZB,
       "cItpSccpGttGtaAddrLenZB": cItpSccpGttGtaAddrLenZB,
       "cItpSccpGttGtaAsName": cItpSccpGttGtaAsName,
       "cItpSccpGttGtaTTorSSNvalue": cItpSccpGttGtaTTorSSNvalue,
       "cItpSccpGttApp": cItpSccpGttApp,
       "cItpSccpGttAppTable": cItpSccpGttAppTable,
       "cItpSccpGttAppTableEntry": cItpSccpGttAppTableEntry,
       "cItpSccpGttAppName": cItpSccpGttAppName,
       "cItpSccpGttAppCost": cItpSccpGttAppCost,
       "cItpSccpGttAppType": cItpSccpGttAppType,
       "cItpSccpGttAppPc": cItpSccpGttAppPc,
       "cItpSccpGttAppSsn": cItpSccpGttAppSsn,
       "cItpSccpGttAppRi": cItpSccpGttAppRi,
       "cItpSccpGttAppMult": cItpSccpGttAppMult,
       "cItpSccpGttAppRefCount": cItpSccpGttAppRefCount,
       "cItpSccpGttAppGr": cItpSccpGttAppGr,
       "cItpSccpGttAppGrTable": cItpSccpGttAppGrTable,
       "cItpSccpGttAppGrTableEntry": cItpSccpGttAppGrTableEntry,
       "cItpSccpGttAppGrName": cItpSccpGttAppGrName,
       "cItpSccpGttAppGrCost": cItpSccpGttAppGrCost,
       "cItpSccpGttAppGrEntNum": cItpSccpGttAppGrEntNum,
       "cItpSccpGttAppGrType": cItpSccpGttAppGrType,
       "cItpSccpGttAppGrPc": cItpSccpGttAppGrPc,
       "cItpSccpGttAppGrSsn": cItpSccpGttAppGrSsn,
       "cItpSccpGttAppGrRi": cItpSccpGttAppGrRi,
       "cItpSccpGttAppGrMult": cItpSccpGttAppGrMult,
       "cItpSccpGttAppGrRefCount": cItpSccpGttAppGrRefCount,
       "cItpSccpGttAppGrAsName": cItpSccpGttAppGrAsName,
       "cItpSccpGttAppGrNewSsn": cItpSccpGttAppGrNewSsn,
       "cItpSccpGttAppGrNumUsed": cItpSccpGttAppGrNumUsed,
       "cItpSccpGttPref": cItpSccpGttPref,
       "cItpSccpGttPrefTable": cItpSccpGttPrefTable,
       "cItpSccpGttPrefTableEntry": cItpSccpGttPrefTableEntry,
       "cItpSccpGttPrefName": cItpSccpGttPrefName,
       "cItpSccpGttPrefInAddr": cItpSccpGttPrefInAddr,
       "cItpSccpGttPrefOutAddr": cItpSccpGttPrefOutAddr,
       "cItpSccpGttPrefTblNAI": cItpSccpGttPrefTblNAI,
       "cItpSccpGttPrefTblNP": cItpSccpGttPrefTblNP,
       "cItpSccpGttPrefItemNAI": cItpSccpGttPrefItemNAI,
       "cItpSccpGttPrefItemNP": cItpSccpGttPrefItemNP,
       "cItpSccpConformance": cItpSccpConformance,
       "cItpSccpMIBCompliances": cItpSccpMIBCompliances,
       "cItpSccpMIBCompliance": cItpSccpMIBCompliance,
       "cItpSccpMIBComplianceRev1": cItpSccpMIBComplianceRev1,
       "cItpSccpMIBComplianceRev2": cItpSccpMIBComplianceRev2,
       "cItpSccpMIBGroups": cItpSccpMIBGroups,
       "cItpSccpScalarsGroup": cItpSccpScalarsGroup,
       "cItpSccpGttConPcGroup": cItpSccpGttConPcGroup,
       "cItpSccpGttMapGroup": cItpSccpGttMapGroup,
       "cItpSccpGttSelGroup": cItpSccpGttSelGroup,
       "cItpSccpGttGtaGroup": cItpSccpGttGtaGroup,
       "cItpSccpGttAppGroup": cItpSccpGttAppGroup,
       "cItpSccpNotificationsGroup": cItpSccpNotificationsGroup,
       "cItpSccpConfigStatusGroup": cItpSccpConfigStatusGroup,
       "cItpSccpGttSelGroupRev1": cItpSccpGttSelGroupRev1,
       "cItpSccpGttGtaGroupRev1": cItpSccpGttGtaGroupRev1,
       "cItpSccpGttAppGrGroup": cItpSccpGttAppGrGroup,
       "cItpSccpGttPrefGroup": cItpSccpGttPrefGroup,
       "cItpSccpGttGtaGroupRev2": cItpSccpGttGtaGroupRev2,
       "cItpSccpGttAppGrGroupRev2": cItpSccpGttAppGrGroupRev2}
)
