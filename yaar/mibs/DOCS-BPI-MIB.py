# SNMP MIB module (DOCS-BPI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-BPI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:24:50 2026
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

(docsIfCmServiceId,
 docsIfCmtsServiceId,
 docsIfMib) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "docsIfCmServiceId",
    "docsIfCmtsServiceId",
    "docsIfMib")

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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

docsBpiMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5)
)
if mibBuilder.loadTexts:
    docsBpiMIB.setRevisions(
        ("2001-03-13 00:00",
         "2000-11-03 19:30",
         "2000-02-16 19:30")
    )
if mibBuilder.loadTexts:
    docsBpiMIB.setLastUpdated("200103130000Z")
if mibBuilder.loadTexts:
    docsBpiMIB.setOrganization("IETF IPCDN Working Group")
if mibBuilder.loadTexts:
    docsBpiMIB.setContactInfo("Rich Woundy Postal: Cisco Systems 250 Apollo Drive Chelmsford, MA 01824 U.S.A. Tel: +1 978 244 8000 E-mail: rwoundy@cisco.com IETF IPCDN Working Group General Discussion: ipcdn@ietf.org Subscribe: http://www.ietf.org/mailman/listinfo/ipcdn Archive: ftp://ftp.ietf.org/ietf-mail-archive/ipcdn Co-chairs: Richard Woundy, rwoundy@cisco.com Andrew Valentine, a.valentine@eu.hns.com")
if mibBuilder.loadTexts:
    docsBpiMIB.setDescription("This is the MIB Module for the DOCSIS Baseline Privacy Interface (BPI) at cable modems (CMs) and cable modem termination systems (CMTSs). CableLabs requires the implementation of this MIB in DOCSIS 1.0 cable modems that implement the Baseline Privacy Interface, as a prerequisite for DOCSIS 1.0 certification.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_DocsBpiMIBObjects_ObjectIdentity = ObjectIdentity
docsBpiMIBObjects = _DocsBpiMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1)
)
_DocsBpiCmObjects_ObjectIdentity = ObjectIdentity
docsBpiCmObjects = _DocsBpiCmObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1)
)
_DocsBpiCmBaseTable_Object = MibTable
docsBpiCmBaseTable = _DocsBpiCmBaseTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1)
)
if mibBuilder.loadTexts:
    docsBpiCmBaseTable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmBaseTable.setDescription("This table describes the basic and authorization-related Baseline Privacy attributes of each CM MAC interface.")
_DocsBpiCmBaseEntry_Object = MibTableRow
docsBpiCmBaseEntry = _DocsBpiCmBaseEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1)
)
docsBpiCmBaseEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsBpiCmBaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmBaseEntry.setDescription("Each entry contains objects describing attributes of one CM MAC interface. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")
_DocsBpiCmPrivacyEnable_Type = TruthValue
_DocsBpiCmPrivacyEnable_Object = MibTableColumn
docsBpiCmPrivacyEnable = _DocsBpiCmPrivacyEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 1),
    _DocsBpiCmPrivacyEnable_Type()
)
docsBpiCmPrivacyEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmPrivacyEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmPrivacyEnable.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.")
if mibBuilder.loadTexts:
    docsBpiCmPrivacyEnable.setDescription("This object identifies whether this CM is provisioned to run Baseline Privacy. This is analogous to the presence (or absence) of the Baseline Privacy Configuration Setting option. The status of each individual SID with respect to Baseline Privacy is captured in the docsBpiCmTEKPrivacyEnable object.")


class _DocsBpiCmPublicKey_Type(OctetString):
    """Custom type docsBpiCmPublicKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(74, 74),
        ValueSizeConstraint(106, 106),
        ValueSizeConstraint(140, 140),
        ValueSizeConstraint(270, 270),
    )


_DocsBpiCmPublicKey_Type.__name__ = "OctetString"
_DocsBpiCmPublicKey_Object = MibTableColumn
docsBpiCmPublicKey = _DocsBpiCmPublicKey_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 2),
    _DocsBpiCmPublicKey_Type()
)
docsBpiCmPublicKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmPublicKey.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmPublicKey.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.2.4.")
if mibBuilder.loadTexts:
    docsBpiCmPublicKey.setDescription("The value of this object is a DER-encoded RSAPublicKey ASN.1 type string, as defined in the RSA Encryption Standard (PKCS #1) [22], corresponding to the public key of the CM. The 74, 106, 140, and 270 byte key encoding lengths correspond to 512 bit, 768 bit, 1024 bit, and 2048 public moduli respectively.")


class _DocsBpiCmAuthState_Type(Integer32):
    """Custom type docsBpiCmAuthState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("authWait", 2),
          ("authorized", 3),
          ("reauthWait", 4),
          ("authRejectWait", 5))
    )


_DocsBpiCmAuthState_Type.__name__ = "Integer32"
_DocsBpiCmAuthState_Object = MibTableColumn
docsBpiCmAuthState = _DocsBpiCmAuthState_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 3),
    _DocsBpiCmAuthState_Type()
)
docsBpiCmAuthState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthState.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthState.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.1.2.1.")
if mibBuilder.loadTexts:
    docsBpiCmAuthState.setDescription("The value of this object is the state of the CM authorization FSM. The start state indicates that FSM is in its initial state.")


class _DocsBpiCmAuthKeySequenceNumber_Type(Integer32):
    """Custom type docsBpiCmAuthKeySequenceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_DocsBpiCmAuthKeySequenceNumber_Type.__name__ = "Integer32"
_DocsBpiCmAuthKeySequenceNumber_Object = MibTableColumn
docsBpiCmAuthKeySequenceNumber = _DocsBpiCmAuthKeySequenceNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 4),
    _DocsBpiCmAuthKeySequenceNumber_Type()
)
docsBpiCmAuthKeySequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthKeySequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthKeySequenceNumber.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.2 and 4.2.2.10.")
if mibBuilder.loadTexts:
    docsBpiCmAuthKeySequenceNumber.setDescription("The value of this object is the authorization key sequence number for this FSM.")
_DocsBpiCmAuthExpires_Type = DateAndTime
_DocsBpiCmAuthExpires_Object = MibTableColumn
docsBpiCmAuthExpires = _DocsBpiCmAuthExpires_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 5),
    _DocsBpiCmAuthExpires_Type()
)
docsBpiCmAuthExpires.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthExpires.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthExpires.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.2 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsBpiCmAuthExpires.setDescription("The value of this object is the actual clock time when the current authorization for this FSM expires. If the CM does not have an active authorization, then the value is of the expiration date and time of the last active authorization.")
_DocsBpiCmAuthReset_Type = TruthValue
_DocsBpiCmAuthReset_Object = MibTableColumn
docsBpiCmAuthReset = _DocsBpiCmAuthReset_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 6),
    _DocsBpiCmAuthReset_Type()
)
docsBpiCmAuthReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmAuthReset.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthReset.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.1.2.3.4.")
if mibBuilder.loadTexts:
    docsBpiCmAuthReset.setDescription("Setting this object to TRUE generates a Reauthorize event in the authorization FSM. Reading this object always returns FALSE.")


class _DocsBpiCmAuthGraceTime_Type(Integer32):
    """Custom type docsBpiCmAuthGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_DocsBpiCmAuthGraceTime_Type.__name__ = "Integer32"
_DocsBpiCmAuthGraceTime_Object = MibTableColumn
docsBpiCmAuthGraceTime = _DocsBpiCmAuthGraceTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 7),
    _DocsBpiCmAuthGraceTime_Type()
)
docsBpiCmAuthGraceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmAuthGraceTime.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.3.")
if mibBuilder.loadTexts:
    docsBpiCmAuthGraceTime.setDescription("The value of this object is the grace time for an authorization key. A CM is expected to start trying to get a new authorization key beginning AuthGraceTime seconds before the authorization key actually expires.")


class _DocsBpiCmTEKGraceTime_Type(Integer32):
    """Custom type docsBpiCmTEKGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_DocsBpiCmTEKGraceTime_Type.__name__ = "Integer32"
_DocsBpiCmTEKGraceTime_Object = MibTableColumn
docsBpiCmTEKGraceTime = _DocsBpiCmTEKGraceTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 8),
    _DocsBpiCmTEKGraceTime_Type()
)
docsBpiCmTEKGraceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmTEKGraceTime.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.6.")
if mibBuilder.loadTexts:
    docsBpiCmTEKGraceTime.setDescription("The value of this object is the grace time for a TEK. A CM is expected to start trying to get a new TEK beginning TEKGraceTime seconds before the TEK actually expires.")


class _DocsBpiCmAuthWaitTimeout_Type(Integer32):
    """Custom type docsBpiCmAuthWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_DocsBpiCmAuthWaitTimeout_Type.__name__ = "Integer32"
_DocsBpiCmAuthWaitTimeout_Object = MibTableColumn
docsBpiCmAuthWaitTimeout = _DocsBpiCmAuthWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 9),
    _DocsBpiCmAuthWaitTimeout_Type()
)
docsBpiCmAuthWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmAuthWaitTimeout.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.1.")
if mibBuilder.loadTexts:
    docsBpiCmAuthWaitTimeout.setDescription("The value of this object is the Authorize Wait Timeout.")


class _DocsBpiCmReauthWaitTimeout_Type(Integer32):
    """Custom type docsBpiCmReauthWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_DocsBpiCmReauthWaitTimeout_Type.__name__ = "Integer32"
_DocsBpiCmReauthWaitTimeout_Object = MibTableColumn
docsBpiCmReauthWaitTimeout = _DocsBpiCmReauthWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 10),
    _DocsBpiCmReauthWaitTimeout_Type()
)
docsBpiCmReauthWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmReauthWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmReauthWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmReauthWaitTimeout.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.2.")
if mibBuilder.loadTexts:
    docsBpiCmReauthWaitTimeout.setDescription("The value of this object is the Reauthorize Wait Timeout in seconds.")


class _DocsBpiCmOpWaitTimeout_Type(Integer32):
    """Custom type docsBpiCmOpWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_DocsBpiCmOpWaitTimeout_Type.__name__ = "Integer32"
_DocsBpiCmOpWaitTimeout_Object = MibTableColumn
docsBpiCmOpWaitTimeout = _DocsBpiCmOpWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 11),
    _DocsBpiCmOpWaitTimeout_Type()
)
docsBpiCmOpWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmOpWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmOpWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmOpWaitTimeout.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.4.")
if mibBuilder.loadTexts:
    docsBpiCmOpWaitTimeout.setDescription("The value of this object is the Operational Wait Timeout in seconds.")


class _DocsBpiCmRekeyWaitTimeout_Type(Integer32):
    """Custom type docsBpiCmRekeyWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_DocsBpiCmRekeyWaitTimeout_Type.__name__ = "Integer32"
_DocsBpiCmRekeyWaitTimeout_Object = MibTableColumn
docsBpiCmRekeyWaitTimeout = _DocsBpiCmRekeyWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 12),
    _DocsBpiCmRekeyWaitTimeout_Type()
)
docsBpiCmRekeyWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmRekeyWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmRekeyWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmRekeyWaitTimeout.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.5.")
if mibBuilder.loadTexts:
    docsBpiCmRekeyWaitTimeout.setDescription("The value of this object is the Rekey Wait Timeout in seconds.")


class _DocsBpiCmAuthRejectWaitTimeout_Type(Integer32):
    """Custom type docsBpiCmAuthRejectWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_DocsBpiCmAuthRejectWaitTimeout_Type.__name__ = "Integer32"
_DocsBpiCmAuthRejectWaitTimeout_Object = MibTableColumn
docsBpiCmAuthRejectWaitTimeout = _DocsBpiCmAuthRejectWaitTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 13),
    _DocsBpiCmAuthRejectWaitTimeout_Type()
)
docsBpiCmAuthRejectWaitTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectWaitTimeout.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.7.")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectWaitTimeout.setDescription("The value of this object is the Authorization Reject Wait Timeout in seconds.")
_DocsBpiCmAuthRequests_Type = Counter32
_DocsBpiCmAuthRequests_Object = MibTableColumn
docsBpiCmAuthRequests = _DocsBpiCmAuthRequests_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 14),
    _DocsBpiCmAuthRequests_Type()
)
docsBpiCmAuthRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthRequests.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.1.")
if mibBuilder.loadTexts:
    docsBpiCmAuthRequests.setDescription("The value of this object is the count of times the CM has transmitted an Authorization Request message.")
_DocsBpiCmAuthReplies_Type = Counter32
_DocsBpiCmAuthReplies_Object = MibTableColumn
docsBpiCmAuthReplies = _DocsBpiCmAuthReplies_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 15),
    _DocsBpiCmAuthReplies_Type()
)
docsBpiCmAuthReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthReplies.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.2.")
if mibBuilder.loadTexts:
    docsBpiCmAuthReplies.setDescription("The value of this object is the count of times the CM has received an Authorization Reply message.")
_DocsBpiCmAuthRejects_Type = Counter32
_DocsBpiCmAuthRejects_Object = MibTableColumn
docsBpiCmAuthRejects = _DocsBpiCmAuthRejects_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 16),
    _DocsBpiCmAuthRejects_Type()
)
docsBpiCmAuthRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejects.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.3.")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejects.setDescription("The value of this object is the count of times the CM has received an Authorization Reject message.")
_DocsBpiCmAuthInvalids_Type = Counter32
_DocsBpiCmAuthInvalids_Object = MibTableColumn
docsBpiCmAuthInvalids = _DocsBpiCmAuthInvalids_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 17),
    _DocsBpiCmAuthInvalids_Type()
)
docsBpiCmAuthInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalids.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.7.")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalids.setDescription("The value of this object is the count of times the CM has received an Authorization Invalid message.")


class _DocsBpiCmAuthRejectErrorCode_Type(Integer32):
    """Custom type docsBpiCmAuthRejectErrorCode based on Integer32"""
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
          ("unknown", 2),
          ("unauthorizedCm", 3),
          ("unauthorizedSid", 4))
    )


_DocsBpiCmAuthRejectErrorCode_Type.__name__ = "Integer32"
_DocsBpiCmAuthRejectErrorCode_Object = MibTableColumn
docsBpiCmAuthRejectErrorCode = _DocsBpiCmAuthRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 18),
    _DocsBpiCmAuthRejectErrorCode_Type()
)
docsBpiCmAuthRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectErrorCode.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.3 and 4.2.2.16.")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Authorization Reject message received by the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Authorization Reject message has been received since reboot.")


class _DocsBpiCmAuthRejectErrorString_Type(DisplayString):
    """Custom type docsBpiCmAuthRejectErrorString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsBpiCmAuthRejectErrorString_Type.__name__ = "DisplayString"
_DocsBpiCmAuthRejectErrorString_Object = MibTableColumn
docsBpiCmAuthRejectErrorString = _DocsBpiCmAuthRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 19),
    _DocsBpiCmAuthRejectErrorString_Type()
)
docsBpiCmAuthRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectErrorString.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.3 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsBpiCmAuthRejectErrorString.setDescription("The value of this object is the Display-String in most recent Authorization Reject message received by the CM. This is a zero length string if no Authorization Reject message has been received since reboot.")


class _DocsBpiCmAuthInvalidErrorCode_Type(Integer32):
    """Custom type docsBpiCmAuthInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedCm", 3),
          ("unsolicited", 5),
          ("invalidKeySequence", 6),
          ("keyRequestAuthenticationFailure", 7))
    )


_DocsBpiCmAuthInvalidErrorCode_Type.__name__ = "Integer32"
_DocsBpiCmAuthInvalidErrorCode_Object = MibTableColumn
docsBpiCmAuthInvalidErrorCode = _DocsBpiCmAuthInvalidErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 20),
    _DocsBpiCmAuthInvalidErrorCode_Type()
)
docsBpiCmAuthInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalidErrorCode.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.7 and 4.2.2.16.")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalidErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Authorization Invalid message received by the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Authorization Invalid message has been received since reboot.")


class _DocsBpiCmAuthInvalidErrorString_Type(DisplayString):
    """Custom type docsBpiCmAuthInvalidErrorString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsBpiCmAuthInvalidErrorString_Type.__name__ = "DisplayString"
_DocsBpiCmAuthInvalidErrorString_Object = MibTableColumn
docsBpiCmAuthInvalidErrorString = _DocsBpiCmAuthInvalidErrorString_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 1, 1, 21),
    _DocsBpiCmAuthInvalidErrorString_Type()
)
docsBpiCmAuthInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalidErrorString.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.7 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsBpiCmAuthInvalidErrorString.setDescription("The value of this object is the Display-String in most recent Authorization Invalid message received by the CM. This is a zero length string if no Authorization Invalid message has been received since reboot.")
_DocsBpiCmTEKTable_Object = MibTable
docsBpiCmTEKTable = _DocsBpiCmTEKTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2)
)
if mibBuilder.loadTexts:
    docsBpiCmTEKTable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKTable.setDescription("This table describes the attributes of each CM Traffic Encryption Key (TEK) association. The CM maintains (no more than) one TEK association per SID per CM MAC interface.")
_DocsBpiCmTEKEntry_Object = MibTableRow
docsBpiCmTEKEntry = _DocsBpiCmTEKEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1)
)
docsBpiCmTEKEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IF-MIB", "docsIfCmServiceId"),
)
if mibBuilder.loadTexts:
    docsBpiCmTEKEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKEntry.setDescription("Each entry contains objects describing the TEK association attributes of one SID. The CM MUST create one entry per unicast SID, regardless of whether the SID was obtained from a Registration Response message, or from an Authorization Reply message.")
_DocsBpiCmTEKPrivacyEnable_Type = TruthValue
_DocsBpiCmTEKPrivacyEnable_Object = MibTableColumn
docsBpiCmTEKPrivacyEnable = _DocsBpiCmTEKPrivacyEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 1),
    _DocsBpiCmTEKPrivacyEnable_Type()
)
docsBpiCmTEKPrivacyEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKPrivacyEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKPrivacyEnable.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.2.")
if mibBuilder.loadTexts:
    docsBpiCmTEKPrivacyEnable.setDescription("This object identifies whether this SID is provisioned to run Baseline Privacy. This is analogous to enabling Baseline Privacy on a provisioned SID using the Class-of-Service Privacy Enable option. Baseline Privacy is not effectively enabled for any SID unless Baseline Privacy is enabled for the CM, which is managed via the docsBpiCmPrivacyEnable object.")


class _DocsBpiCmTEKState_Type(Integer32):
    """Custom type docsBpiCmTEKState based on Integer32"""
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
        *(("start", 1),
          ("opWait", 2),
          ("opReauthWait", 3),
          ("operational", 4),
          ("rekeyWait", 5),
          ("rekeyReauthWait", 6))
    )


_DocsBpiCmTEKState_Type.__name__ = "Integer32"
_DocsBpiCmTEKState_Object = MibTableColumn
docsBpiCmTEKState = _DocsBpiCmTEKState_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 2),
    _DocsBpiCmTEKState_Type()
)
docsBpiCmTEKState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKState.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKState.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.1.3.1.")
if mibBuilder.loadTexts:
    docsBpiCmTEKState.setDescription("The value of this object is the state of the indicated TEK FSM. The start(1) state indicates that FSM is in its initial state.")
_DocsBpiCmTEKExpiresOld_Type = DateAndTime
_DocsBpiCmTEKExpiresOld_Object = MibTableColumn
docsBpiCmTEKExpiresOld = _DocsBpiCmTEKExpiresOld_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 3),
    _DocsBpiCmTEKExpiresOld_Type()
)
docsBpiCmTEKExpiresOld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKExpiresOld.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKExpiresOld.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.5 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsBpiCmTEKExpiresOld.setDescription("The value of this object is the actual clock time for expiration of the immediate predecessor of the most recent TEK for this FSM. If this FSM has only one TEK, then the value is the time of activation of this FSM.")
_DocsBpiCmTEKExpiresNew_Type = DateAndTime
_DocsBpiCmTEKExpiresNew_Object = MibTableColumn
docsBpiCmTEKExpiresNew = _DocsBpiCmTEKExpiresNew_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 4),
    _DocsBpiCmTEKExpiresNew_Type()
)
docsBpiCmTEKExpiresNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKExpiresNew.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKExpiresNew.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.5 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsBpiCmTEKExpiresNew.setDescription("The value of this object is the actual clock time for expiration of the most recent TEK for this FSM.")
_DocsBpiCmTEKKeyRequests_Type = Counter32
_DocsBpiCmTEKKeyRequests_Object = MibTableColumn
docsBpiCmTEKKeyRequests = _DocsBpiCmTEKKeyRequests_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 5),
    _DocsBpiCmTEKKeyRequests_Type()
)
docsBpiCmTEKKeyRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRequests.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.4.")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRequests.setDescription("The value of this object is the count of times the CM has transmitted a Key Request message.")
_DocsBpiCmTEKKeyReplies_Type = Counter32
_DocsBpiCmTEKKeyReplies_Object = MibTableColumn
docsBpiCmTEKKeyReplies = _DocsBpiCmTEKKeyReplies_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 6),
    _DocsBpiCmTEKKeyReplies_Type()
)
docsBpiCmTEKKeyReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyReplies.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.5.")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyReplies.setDescription("The value of this object is the count of times the CM has received a Key Reply message, including a message whose authentication failed.")
_DocsBpiCmTEKKeyRejects_Type = Counter32
_DocsBpiCmTEKKeyRejects_Object = MibTableColumn
docsBpiCmTEKKeyRejects = _DocsBpiCmTEKKeyRejects_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 7),
    _DocsBpiCmTEKKeyRejects_Type()
)
docsBpiCmTEKKeyRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejects.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.6.")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejects.setDescription("The value of this object is the count of times the CM has received a Key Reject message, including a message whose authentication failed.")
_DocsBpiCmTEKInvalids_Type = Counter32
_DocsBpiCmTEKInvalids_Object = MibTableColumn
docsBpiCmTEKInvalids = _DocsBpiCmTEKInvalids_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 8),
    _DocsBpiCmTEKInvalids_Type()
)
docsBpiCmTEKInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalids.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.8.")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalids.setDescription("The value of this object is the count of times the CM has received a TEK Invalid message, including a message whose authentication failed.")
_DocsBpiCmTEKAuthPends_Type = Counter32
_DocsBpiCmTEKAuthPends_Object = MibTableColumn
docsBpiCmTEKAuthPends = _DocsBpiCmTEKAuthPends_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 9),
    _DocsBpiCmTEKAuthPends_Type()
)
docsBpiCmTEKAuthPends.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKAuthPends.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKAuthPends.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.1.3.3.3.")
if mibBuilder.loadTexts:
    docsBpiCmTEKAuthPends.setDescription("The value of this object is the count of times an Authorization Pending (Auth Pend) event occurred in this FSM.")


class _DocsBpiCmTEKKeyRejectErrorCode_Type(Integer32):
    """Custom type docsBpiCmTEKKeyRejectErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedSid", 4))
    )


_DocsBpiCmTEKKeyRejectErrorCode_Type.__name__ = "Integer32"
_DocsBpiCmTEKKeyRejectErrorCode_Object = MibTableColumn
docsBpiCmTEKKeyRejectErrorCode = _DocsBpiCmTEKKeyRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 10),
    _DocsBpiCmTEKKeyRejectErrorCode_Type()
)
docsBpiCmTEKKeyRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejectErrorCode.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.1.2.6 and 4.2.2.16.")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Key Reject message received by the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Key Reject message has been received since reboot.")


class _DocsBpiCmTEKKeyRejectErrorString_Type(DisplayString):
    """Custom type docsBpiCmTEKKeyRejectErrorString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsBpiCmTEKKeyRejectErrorString_Type.__name__ = "DisplayString"
_DocsBpiCmTEKKeyRejectErrorString_Object = MibTableColumn
docsBpiCmTEKKeyRejectErrorString = _DocsBpiCmTEKKeyRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 11),
    _DocsBpiCmTEKKeyRejectErrorString_Type()
)
docsBpiCmTEKKeyRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejectErrorString.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.1.2.6 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsBpiCmTEKKeyRejectErrorString.setDescription("The value of this object is the Display-String in most recent Key Reject message received by the CM. This is a zero length string if no Key Reject message has been received since reboot.")


class _DocsBpiCmTEKInvalidErrorCode_Type(Integer32):
    """Custom type docsBpiCmTEKInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              6)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("invalidKeySequence", 6))
    )


_DocsBpiCmTEKInvalidErrorCode_Type.__name__ = "Integer32"
_DocsBpiCmTEKInvalidErrorCode_Object = MibTableColumn
docsBpiCmTEKInvalidErrorCode = _DocsBpiCmTEKInvalidErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 12),
    _DocsBpiCmTEKInvalidErrorCode_Type()
)
docsBpiCmTEKInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalidErrorCode.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.1.2.8 and 4.2.2.16.")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalidErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent TEK Invalid message received by the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no TEK Invalid message has been received since reboot.")


class _DocsBpiCmTEKInvalidErrorString_Type(DisplayString):
    """Custom type docsBpiCmTEKInvalidErrorString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsBpiCmTEKInvalidErrorString_Type.__name__ = "DisplayString"
_DocsBpiCmTEKInvalidErrorString_Object = MibTableColumn
docsBpiCmTEKInvalidErrorString = _DocsBpiCmTEKInvalidErrorString_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 1, 2, 1, 13),
    _DocsBpiCmTEKInvalidErrorString_Type()
)
docsBpiCmTEKInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalidErrorString.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.1.2.8 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsBpiCmTEKInvalidErrorString.setDescription("The value of this object is the Display-String in most recent TEK Invalid message received by the CM. This is a zero length string if no TEK Invalid message has been received since reboot.")
_DocsBpiCmtsObjects_ObjectIdentity = ObjectIdentity
docsBpiCmtsObjects = _DocsBpiCmtsObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2)
)
_DocsBpiCmtsBaseTable_Object = MibTable
docsBpiCmtsBaseTable = _DocsBpiCmtsBaseTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1)
)
if mibBuilder.loadTexts:
    docsBpiCmtsBaseTable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsBaseTable.setDescription("This table describes the basic Baseline Privacy attributes of each CMTS MAC interface.")
_DocsBpiCmtsBaseEntry_Object = MibTableRow
docsBpiCmtsBaseEntry = _DocsBpiCmtsBaseEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1)
)
docsBpiCmtsBaseEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsBpiCmtsBaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsBaseEntry.setDescription("Each entry contains objects describing attributes of one CMTS MAC interface. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")


class _DocsBpiCmtsDefaultAuthLifetime_Type(Integer32):
    """Custom type docsBpiCmtsDefaultAuthLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6048000),
    )


_DocsBpiCmtsDefaultAuthLifetime_Type.__name__ = "Integer32"
_DocsBpiCmtsDefaultAuthLifetime_Object = MibTableColumn
docsBpiCmtsDefaultAuthLifetime = _DocsBpiCmtsDefaultAuthLifetime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1, 1),
    _DocsBpiCmtsDefaultAuthLifetime_Type()
)
docsBpiCmtsDefaultAuthLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultAuthLifetime.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultAuthLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultAuthLifetime.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.2.")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultAuthLifetime.setDescription("The value of this object is the default lifetime, in seconds, the CMTS assigns to a new authorization key.")


class _DocsBpiCmtsDefaultTEKLifetime_Type(Integer32):
    """Custom type docsBpiCmtsDefaultTEKLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 604800),
    )


_DocsBpiCmtsDefaultTEKLifetime_Type.__name__ = "Integer32"
_DocsBpiCmtsDefaultTEKLifetime_Object = MibTableColumn
docsBpiCmtsDefaultTEKLifetime = _DocsBpiCmtsDefaultTEKLifetime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1, 2),
    _DocsBpiCmtsDefaultTEKLifetime_Type()
)
docsBpiCmtsDefaultTEKLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultTEKLifetime.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultTEKLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultTEKLifetime.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.2.")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultTEKLifetime.setDescription("The value of this object is the default lifetime, in seconds, the CMTS assigns to a new Traffic Encryption Key (TEK).")


class _DocsBpiCmtsDefaultAuthGraceTime_Type(Integer32):
    """Custom type docsBpiCmtsDefaultAuthGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_DocsBpiCmtsDefaultAuthGraceTime_Type.__name__ = "Integer32"
_DocsBpiCmtsDefaultAuthGraceTime_Object = MibTableColumn
docsBpiCmtsDefaultAuthGraceTime = _DocsBpiCmtsDefaultAuthGraceTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1, 3),
    _DocsBpiCmtsDefaultAuthGraceTime_Type()
)
docsBpiCmtsDefaultAuthGraceTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultAuthGraceTime.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultAuthGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultAuthGraceTime.setDescription("This object was obsoleted because the provisioning system, not the CMTS, manages the authorization key grace time for DOCSIS CMs.")


class _DocsBpiCmtsDefaultTEKGraceTime_Type(Integer32):
    """Custom type docsBpiCmtsDefaultTEKGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_DocsBpiCmtsDefaultTEKGraceTime_Type.__name__ = "Integer32"
_DocsBpiCmtsDefaultTEKGraceTime_Object = MibTableColumn
docsBpiCmtsDefaultTEKGraceTime = _DocsBpiCmtsDefaultTEKGraceTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1, 4),
    _DocsBpiCmtsDefaultTEKGraceTime_Type()
)
docsBpiCmtsDefaultTEKGraceTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultTEKGraceTime.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultTEKGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmtsDefaultTEKGraceTime.setDescription("This object was obsoleted because the provisioning system, not the CMTS, manages the Traffic Encryption Key (TEK) grace time for DOCSIS CMs.")
_DocsBpiCmtsAuthRequests_Type = Counter32
_DocsBpiCmtsAuthRequests_Object = MibTableColumn
docsBpiCmtsAuthRequests = _DocsBpiCmtsAuthRequests_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1, 5),
    _DocsBpiCmtsAuthRequests_Type()
)
docsBpiCmtsAuthRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRequests.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.1.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRequests.setDescription("The value of this object is the count of times the CMTS has received an Authorization Request message from any CM.")
_DocsBpiCmtsAuthReplies_Type = Counter32
_DocsBpiCmtsAuthReplies_Object = MibTableColumn
docsBpiCmtsAuthReplies = _DocsBpiCmtsAuthReplies_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1, 6),
    _DocsBpiCmtsAuthReplies_Type()
)
docsBpiCmtsAuthReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthReplies.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.2.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthReplies.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Reply message to any CM.")
_DocsBpiCmtsAuthRejects_Type = Counter32
_DocsBpiCmtsAuthRejects_Object = MibTableColumn
docsBpiCmtsAuthRejects = _DocsBpiCmtsAuthRejects_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1, 7),
    _DocsBpiCmtsAuthRejects_Type()
)
docsBpiCmtsAuthRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejects.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.3.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejects.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Reject message to any CM.")
_DocsBpiCmtsAuthInvalids_Type = Counter32
_DocsBpiCmtsAuthInvalids_Object = MibTableColumn
docsBpiCmtsAuthInvalids = _DocsBpiCmtsAuthInvalids_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 1, 1, 8),
    _DocsBpiCmtsAuthInvalids_Type()
)
docsBpiCmtsAuthInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalids.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.7.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalids.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Invalid message to any CM.")
_DocsBpiCmtsAuthTable_Object = MibTable
docsBpiCmtsAuthTable = _DocsBpiCmtsAuthTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2)
)
if mibBuilder.loadTexts:
    docsBpiCmtsAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthTable.setDescription("This table describes the attributes of each CM authorization association. The CMTS maintains one authorization association with each Baseline Privacy-enabled CM on each CMTS MAC interface.")
_DocsBpiCmtsAuthEntry_Object = MibTableRow
docsBpiCmtsAuthEntry = _DocsBpiCmtsAuthEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1)
)
docsBpiCmtsAuthEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-BPI-MIB", "docsBpiCmtsAuthCmMacAddress"),
)
if mibBuilder.loadTexts:
    docsBpiCmtsAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthEntry.setDescription("Each entry contains objects describing attributes of one authorization association. The CMTS MUST create one entry per CM per MAC interface, based on the receipt of an Authorization Request message, and MUST not delete the entry before the CM authorization permanently expires.")
_DocsBpiCmtsAuthCmMacAddress_Type = MacAddress
_DocsBpiCmtsAuthCmMacAddress_Object = MibTableColumn
docsBpiCmtsAuthCmMacAddress = _DocsBpiCmtsAuthCmMacAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 1),
    _DocsBpiCmtsAuthCmMacAddress_Type()
)
docsBpiCmtsAuthCmMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmMacAddress.setDescription("The value of this object is the physical address of the CM to which the authorization association applies.")


class _DocsBpiCmtsAuthCmPublicKey_Type(OctetString):
    """Custom type docsBpiCmtsAuthCmPublicKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(74, 74),
        ValueSizeConstraint(106, 106),
        ValueSizeConstraint(140, 140),
        ValueSizeConstraint(270, 270),
    )


_DocsBpiCmtsAuthCmPublicKey_Type.__name__ = "OctetString"
_DocsBpiCmtsAuthCmPublicKey_Object = MibTableColumn
docsBpiCmtsAuthCmPublicKey = _DocsBpiCmtsAuthCmPublicKey_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 2),
    _DocsBpiCmtsAuthCmPublicKey_Type()
)
docsBpiCmtsAuthCmPublicKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmPublicKey.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmPublicKey.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.2.4.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmPublicKey.setDescription("The value of this object is a DER-encoded RSAPublicKey ASN.1 type string, as defined in the RSA Encryption Standard (PKCS #1) [22], corresponding to the public key of the CM. The 74, 106, 140, and 270 byte key encoding lengths correspond to 512 bit, 768 bit, 1024 bit, and 2048 public moduli respectively. This is a zero-length string if the CMTS does not retain the public key.")


class _DocsBpiCmtsAuthCmKeySequenceNumber_Type(Integer32):
    """Custom type docsBpiCmtsAuthCmKeySequenceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_DocsBpiCmtsAuthCmKeySequenceNumber_Type.__name__ = "Integer32"
_DocsBpiCmtsAuthCmKeySequenceNumber_Object = MibTableColumn
docsBpiCmtsAuthCmKeySequenceNumber = _DocsBpiCmtsAuthCmKeySequenceNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 3),
    _DocsBpiCmtsAuthCmKeySequenceNumber_Type()
)
docsBpiCmtsAuthCmKeySequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmKeySequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmKeySequenceNumber.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.2 and 4.2.2.10.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmKeySequenceNumber.setDescription("The value of this object is the authorization key sequence number for this CM.")
_DocsBpiCmtsAuthCmExpires_Type = DateAndTime
_DocsBpiCmtsAuthCmExpires_Object = MibTableColumn
docsBpiCmtsAuthCmExpires = _DocsBpiCmtsAuthCmExpires_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 4),
    _DocsBpiCmtsAuthCmExpires_Type()
)
docsBpiCmtsAuthCmExpires.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmExpires.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmExpires.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.2 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmExpires.setDescription("The value of this object is the actual clock time when the current authorization for this CM expires. If this CM does not have an active authorization, then the value is of the expiration date and time of the last active authorization.")


class _DocsBpiCmtsAuthCmLifetime_Type(Integer32):
    """Custom type docsBpiCmtsAuthCmLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6048000),
    )


_DocsBpiCmtsAuthCmLifetime_Type.__name__ = "Integer32"
_DocsBpiCmtsAuthCmLifetime_Object = MibTableColumn
docsBpiCmtsAuthCmLifetime = _DocsBpiCmtsAuthCmLifetime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 5),
    _DocsBpiCmtsAuthCmLifetime_Type()
)
docsBpiCmtsAuthCmLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmLifetime.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmLifetime.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.2 and Appendix A.2.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmLifetime.setDescription("The value of this object is the lifetime, in seconds, the CMTS assigns to an authorization key for this CM.")


class _DocsBpiCmtsAuthCmGraceTime_Type(Integer32):
    """Custom type docsBpiCmtsAuthCmGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_DocsBpiCmtsAuthCmGraceTime_Type.__name__ = "Integer32"
_DocsBpiCmtsAuthCmGraceTime_Object = MibTableColumn
docsBpiCmtsAuthCmGraceTime = _DocsBpiCmtsAuthCmGraceTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 6),
    _DocsBpiCmtsAuthCmGraceTime_Type()
)
docsBpiCmtsAuthCmGraceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmGraceTime.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.3.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmGraceTime.setDescription("The value of this object is the grace time for the authorization key in seconds. The CM is expected to start trying to get a new authorization key beginning AuthGraceTime seconds before the authorization key actually expires.")


class _DocsBpiCmtsAuthCmReset_Type(Integer32):
    """Custom type docsBpiCmtsAuthCmReset based on Integer32"""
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
        *(("noResetRequested", 1),
          ("invalidateAuth", 2),
          ("sendAuthInvalid", 3),
          ("invalidateTeks", 4))
    )


_DocsBpiCmtsAuthCmReset_Type.__name__ = "Integer32"
_DocsBpiCmtsAuthCmReset_Object = MibTableColumn
docsBpiCmtsAuthCmReset = _DocsBpiCmtsAuthCmReset_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 7),
    _DocsBpiCmtsAuthCmReset_Type()
)
docsBpiCmtsAuthCmReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmReset.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmReset.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.1.2.3.4, 4.1.2.3.5, and 4.1.3.3.5.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmReset.setDescription("Setting this object to invalidateAuth(2) causes the CMTS to invalidate the current CM authorization key, but not to transmit an Authorization Invalid message nor to invalidate unicast TEKs. Setting this object to sendAuthInvalid(3) causes the CMTS to invalidate the current CM authorization key, and to transmit an Authorization Invalid message to the CM, but not to invalidate unicast TEKs. Setting this object to invalidateTeks(4) causes the CMTS to invalidate the current CM authorization key, to transmit an Authorization Invalid message to the CM, and to invalidate all unicast TEKs associated with this CM authorization. Reading this object returns the most-recently-set value of this object, or returns noResetRequested(1) if the object has not been set since the last CMTS reboot.")
_DocsBpiCmtsAuthCmRequests_Type = Counter32
_DocsBpiCmtsAuthCmRequests_Object = MibTableColumn
docsBpiCmtsAuthCmRequests = _DocsBpiCmtsAuthCmRequests_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 8),
    _DocsBpiCmtsAuthCmRequests_Type()
)
docsBpiCmtsAuthCmRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmRequests.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.1.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmRequests.setDescription("The value of this object is the count of times the CMTS has received an Authorization Request message from this CM.")
_DocsBpiCmtsAuthCmReplies_Type = Counter32
_DocsBpiCmtsAuthCmReplies_Object = MibTableColumn
docsBpiCmtsAuthCmReplies = _DocsBpiCmtsAuthCmReplies_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 9),
    _DocsBpiCmtsAuthCmReplies_Type()
)
docsBpiCmtsAuthCmReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmReplies.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.2.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmReplies.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Reply message to this CM.")
_DocsBpiCmtsAuthCmRejects_Type = Counter32
_DocsBpiCmtsAuthCmRejects_Object = MibTableColumn
docsBpiCmtsAuthCmRejects = _DocsBpiCmtsAuthCmRejects_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 10),
    _DocsBpiCmtsAuthCmRejects_Type()
)
docsBpiCmtsAuthCmRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmRejects.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.3.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmRejects.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Reject message to this CM.")
_DocsBpiCmtsAuthCmInvalids_Type = Counter32
_DocsBpiCmtsAuthCmInvalids_Object = MibTableColumn
docsBpiCmtsAuthCmInvalids = _DocsBpiCmtsAuthCmInvalids_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 11),
    _DocsBpiCmtsAuthCmInvalids_Type()
)
docsBpiCmtsAuthCmInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmInvalids.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.7.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthCmInvalids.setDescription("The value of this object is the count of times the CMTS has transmitted an Authorization Invalid message to this CM.")


class _DocsBpiCmtsAuthRejectErrorCode_Type(Integer32):
    """Custom type docsBpiCmtsAuthRejectErrorCode based on Integer32"""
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
          ("unknown", 2),
          ("unauthorizedCm", 3),
          ("unauthorizedSid", 4))
    )


_DocsBpiCmtsAuthRejectErrorCode_Type.__name__ = "Integer32"
_DocsBpiCmtsAuthRejectErrorCode_Object = MibTableColumn
docsBpiCmtsAuthRejectErrorCode = _DocsBpiCmtsAuthRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 12),
    _DocsBpiCmtsAuthRejectErrorCode_Type()
)
docsBpiCmtsAuthRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejectErrorCode.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.3 and 4.2.2.16.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Authorization Reject message transmitted to the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Authorization Reject message has been transmitted to the CM.")


class _DocsBpiCmtsAuthRejectErrorString_Type(DisplayString):
    """Custom type docsBpiCmtsAuthRejectErrorString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsBpiCmtsAuthRejectErrorString_Type.__name__ = "DisplayString"
_DocsBpiCmtsAuthRejectErrorString_Object = MibTableColumn
docsBpiCmtsAuthRejectErrorString = _DocsBpiCmtsAuthRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 13),
    _DocsBpiCmtsAuthRejectErrorString_Type()
)
docsBpiCmtsAuthRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejectErrorString.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.3 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthRejectErrorString.setDescription("The value of this object is the Display-String in most recent Authorization Reject message transmitted to the CM. This is a zero length string if no Authorization Reject message has been transmitted to the CM.")


class _DocsBpiCmtsAuthInvalidErrorCode_Type(Integer32):
    """Custom type docsBpiCmtsAuthInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedCm", 3),
          ("unsolicited", 5),
          ("invalidKeySequence", 6),
          ("keyRequestAuthenticationFailure", 7))
    )


_DocsBpiCmtsAuthInvalidErrorCode_Type.__name__ = "Integer32"
_DocsBpiCmtsAuthInvalidErrorCode_Object = MibTableColumn
docsBpiCmtsAuthInvalidErrorCode = _DocsBpiCmtsAuthInvalidErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 14),
    _DocsBpiCmtsAuthInvalidErrorCode_Type()
)
docsBpiCmtsAuthInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalidErrorCode.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.7 and 4.2.2.16.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalidErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in most recent Authorization Invalid message transmitted to the CM. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Authorization Invalid message has been transmitted to the CM.")


class _DocsBpiCmtsAuthInvalidErrorString_Type(DisplayString):
    """Custom type docsBpiCmtsAuthInvalidErrorString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsBpiCmtsAuthInvalidErrorString_Type.__name__ = "DisplayString"
_DocsBpiCmtsAuthInvalidErrorString_Object = MibTableColumn
docsBpiCmtsAuthInvalidErrorString = _DocsBpiCmtsAuthInvalidErrorString_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 2, 1, 15),
    _DocsBpiCmtsAuthInvalidErrorString_Type()
)
docsBpiCmtsAuthInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalidErrorString.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.7 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsBpiCmtsAuthInvalidErrorString.setDescription("The value of this object is the Display-String in most recent Authorization Invalid message transmitted to the CM. This is a zero length string if no Authorization Invalid message has been transmitted to the CM.")
_DocsBpiCmtsTEKTable_Object = MibTable
docsBpiCmtsTEKTable = _DocsBpiCmtsTEKTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3)
)
if mibBuilder.loadTexts:
    docsBpiCmtsTEKTable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKTable.setDescription("This table describes the attributes of each CM Traffic Encryption Key (TEK) association. The CMTS maintains one TEK association per BPI SID on each CMTS MAC interface.")
_DocsBpiCmtsTEKEntry_Object = MibTableRow
docsBpiCmtsTEKEntry = _DocsBpiCmtsTEKEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1)
)
docsBpiCmtsTEKEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IF-MIB", "docsIfCmtsServiceId"),
)
if mibBuilder.loadTexts:
    docsBpiCmtsTEKEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKEntry.setDescription("Each entry contains objects describing attributes of one TEK association on a particular CMTS MAC interface. The CMTS MUST create one entry per SID per MAC interface, based on the receipt of an Key Request message, and MUST not delete the entry before the CM authorization for the SID permanently expires.")


class _DocsBpiCmtsTEKLifetime_Type(Integer32):
    """Custom type docsBpiCmtsTEKLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 604800),
    )


_DocsBpiCmtsTEKLifetime_Type.__name__ = "Integer32"
_DocsBpiCmtsTEKLifetime_Object = MibTableColumn
docsBpiCmtsTEKLifetime = _DocsBpiCmtsTEKLifetime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 1),
    _DocsBpiCmtsTEKLifetime_Type()
)
docsBpiCmtsTEKLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKLifetime.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKLifetime.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.5 and Appendix A.2.")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKLifetime.setDescription("The value of this object is the lifetime, in seconds, the CMTS assigns to keys for this TEK association.")


class _DocsBpiCmtsTEKGraceTime_Type(Integer32):
    """Custom type docsBpiCmtsTEKGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_DocsBpiCmtsTEKGraceTime_Type.__name__ = "Integer32"
_DocsBpiCmtsTEKGraceTime_Object = MibTableColumn
docsBpiCmtsTEKGraceTime = _DocsBpiCmtsTEKGraceTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 2),
    _DocsBpiCmtsTEKGraceTime_Type()
)
docsBpiCmtsTEKGraceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKGraceTime.setReference("DOCSIS Baseline Privacy Interface Specification, Appendix A.1.1.1.6.")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKGraceTime.setDescription("The value of this object is the grace time for the TEK in seconds. The CM is expected to start trying to get a new TEK beginning TEKGraceTime seconds before the TEK actually expires.")
_DocsBpiCmtsTEKExpiresOld_Type = DateAndTime
_DocsBpiCmtsTEKExpiresOld_Object = MibTableColumn
docsBpiCmtsTEKExpiresOld = _DocsBpiCmtsTEKExpiresOld_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 3),
    _DocsBpiCmtsTEKExpiresOld_Type()
)
docsBpiCmtsTEKExpiresOld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKExpiresOld.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKExpiresOld.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.5 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKExpiresOld.setDescription("The value of this object is the actual clock time for expiration of the immediate predecessor of the most recent TEK for this FSM. If this FSM has only one TEK, then the value is the time of activation of this FSM.")
_DocsBpiCmtsTEKExpiresNew_Type = DateAndTime
_DocsBpiCmtsTEKExpiresNew_Object = MibTableColumn
docsBpiCmtsTEKExpiresNew = _DocsBpiCmtsTEKExpiresNew_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 4),
    _DocsBpiCmtsTEKExpiresNew_Type()
)
docsBpiCmtsTEKExpiresNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKExpiresNew.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKExpiresNew.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.5 and 4.2.2.9.")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKExpiresNew.setDescription("The value of this object is the actual clock time for expiration of the most recent TEK for this FSM.")
_DocsBpiCmtsTEKReset_Type = TruthValue
_DocsBpiCmtsTEKReset_Object = MibTableColumn
docsBpiCmtsTEKReset = _DocsBpiCmtsTEKReset_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 5),
    _DocsBpiCmtsTEKReset_Type()
)
docsBpiCmtsTEKReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKReset.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKReset.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.1.3.3.5.")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKReset.setDescription("Setting this object to TRUE causes the CMTS to invalidate the current active TEK(s) (plural due to key transition periods), and to generate a new TEK for the associated SID; the CMTS MAY also generate an unsolicited TEK Invalid message, to optimize the TEK synchronization between the CMTS and the CM. Reading this object always returns FALSE.")
_DocsBpiCmtsKeyRequests_Type = Counter32
_DocsBpiCmtsKeyRequests_Object = MibTableColumn
docsBpiCmtsKeyRequests = _DocsBpiCmtsKeyRequests_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 6),
    _DocsBpiCmtsKeyRequests_Type()
)
docsBpiCmtsKeyRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRequests.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRequests.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.4.")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRequests.setDescription("The value of this object is the count of times the CMTS has received a Key Request message.")
_DocsBpiCmtsKeyReplies_Type = Counter32
_DocsBpiCmtsKeyReplies_Object = MibTableColumn
docsBpiCmtsKeyReplies = _DocsBpiCmtsKeyReplies_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 7),
    _DocsBpiCmtsKeyReplies_Type()
)
docsBpiCmtsKeyReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyReplies.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyReplies.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.5.")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyReplies.setDescription("The value of this object is the count of times the CMTS has transmitted a Key Reply message.")
_DocsBpiCmtsKeyRejects_Type = Counter32
_DocsBpiCmtsKeyRejects_Object = MibTableColumn
docsBpiCmtsKeyRejects = _DocsBpiCmtsKeyRejects_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 8),
    _DocsBpiCmtsKeyRejects_Type()
)
docsBpiCmtsKeyRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejects.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejects.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.6.")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejects.setDescription("The value of this object is the count of times the CMTS has transmitted a Key Reject message.")
_DocsBpiCmtsTEKInvalids_Type = Counter32
_DocsBpiCmtsTEKInvalids_Object = MibTableColumn
docsBpiCmtsTEKInvalids = _DocsBpiCmtsTEKInvalids_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 9),
    _DocsBpiCmtsTEKInvalids_Type()
)
docsBpiCmtsTEKInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalids.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalids.setReference("DOCSIS Baseline Privacy Interface Specification, Section 4.2.1.8.")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalids.setDescription("The value of this object is the count of times the CMTS has transmitted a TEK Invalid message.")


class _DocsBpiCmtsKeyRejectErrorCode_Type(Integer32):
    """Custom type docsBpiCmtsKeyRejectErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("unauthorizedSid", 4))
    )


_DocsBpiCmtsKeyRejectErrorCode_Type.__name__ = "Integer32"
_DocsBpiCmtsKeyRejectErrorCode_Object = MibTableColumn
docsBpiCmtsKeyRejectErrorCode = _DocsBpiCmtsKeyRejectErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 10),
    _DocsBpiCmtsKeyRejectErrorCode_Type()
)
docsBpiCmtsKeyRejectErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejectErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejectErrorCode.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.6 and 4.2.2.16.")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejectErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in the most recent Key Reject message sent in response to a Key Request for this BPI SID. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no Key Reject message has been received since reboot.")


class _DocsBpiCmtsKeyRejectErrorString_Type(DisplayString):
    """Custom type docsBpiCmtsKeyRejectErrorString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsBpiCmtsKeyRejectErrorString_Type.__name__ = "DisplayString"
_DocsBpiCmtsKeyRejectErrorString_Object = MibTableColumn
docsBpiCmtsKeyRejectErrorString = _DocsBpiCmtsKeyRejectErrorString_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 11),
    _DocsBpiCmtsKeyRejectErrorString_Type()
)
docsBpiCmtsKeyRejectErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejectErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejectErrorString.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.6 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsBpiCmtsKeyRejectErrorString.setDescription("The value of this object is the Display-String in the most recent Key Reject message sent in response to a Key Request for this BPI SID. This is a zero length string if no Key Reject message has been received since reboot.")


class _DocsBpiCmtsTEKInvalidErrorCode_Type(Integer32):
    """Custom type docsBpiCmtsTEKInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              6)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unknown", 2),
          ("invalidKeySequence", 6))
    )


_DocsBpiCmtsTEKInvalidErrorCode_Type.__name__ = "Integer32"
_DocsBpiCmtsTEKInvalidErrorCode_Object = MibTableColumn
docsBpiCmtsTEKInvalidErrorCode = _DocsBpiCmtsTEKInvalidErrorCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 12),
    _DocsBpiCmtsTEKInvalidErrorCode_Type()
)
docsBpiCmtsTEKInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalidErrorCode.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.8 and 4.2.2.16.")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalidErrorCode.setDescription("The value of this object is the enumerated description of the Error-Code in the most recent TEK Invalid message sent in association with this BPI SID. This has value unknown(2) if the last Error-Code value was 0, and none(1) if no TEK Invalid message has been received since reboot.")


class _DocsBpiCmtsTEKInvalidErrorString_Type(DisplayString):
    """Custom type docsBpiCmtsTEKInvalidErrorString based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_DocsBpiCmtsTEKInvalidErrorString_Type.__name__ = "DisplayString"
_DocsBpiCmtsTEKInvalidErrorString_Object = MibTableColumn
docsBpiCmtsTEKInvalidErrorString = _DocsBpiCmtsTEKInvalidErrorString_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 3, 1, 13),
    _DocsBpiCmtsTEKInvalidErrorString_Type()
)
docsBpiCmtsTEKInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalidErrorString.setReference("DOCSIS Baseline Privacy Interface Specification, Sections 4.2.1.8 and 4.2.2.6.")
if mibBuilder.loadTexts:
    docsBpiCmtsTEKInvalidErrorString.setDescription("The value of this object is the Display-String in the most recent TEK Invalid message sent in association with this BPI SID. This is a zero length string if no TEK Invalid message has been received since reboot.")
_DocsBpiMulticastControl_ObjectIdentity = ObjectIdentity
docsBpiMulticastControl = _DocsBpiMulticastControl_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4)
)
_DocsBpiIpMulticastMapTable_Object = MibTable
docsBpiIpMulticastMapTable = _DocsBpiIpMulticastMapTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 1)
)
if mibBuilder.loadTexts:
    docsBpiIpMulticastMapTable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiIpMulticastMapTable.setDescription("This table describes the mapping of IP multicast address prefixes to multicast SIDs on each CMTS MAC interface.")
_DocsBpiIpMulticastMapEntry_Object = MibTableRow
docsBpiIpMulticastMapEntry = _DocsBpiIpMulticastMapEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 1, 1)
)
docsBpiIpMulticastMapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-BPI-MIB", "docsBpiIpMulticastAddress"),
    (0, "DOCS-BPI-MIB", "docsBpiIpMulticastPrefixLength"),
)
if mibBuilder.loadTexts:
    docsBpiIpMulticastMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiIpMulticastMapEntry.setDescription("Each entry contains objects describing the mapping of one IP multicast address prefix to one multicast SID on one CMTS MAC interface. The CMTS uses the mapping when forwarding downstream IP multicast traffic.")
_DocsBpiIpMulticastAddress_Type = IpAddress
_DocsBpiIpMulticastAddress_Object = MibTableColumn
docsBpiIpMulticastAddress = _DocsBpiIpMulticastAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 1, 1, 1),
    _DocsBpiIpMulticastAddress_Type()
)
docsBpiIpMulticastAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsBpiIpMulticastAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiIpMulticastAddress.setDescription("This object represents the IP multicast address (prefix) to be mapped by this row, in conjunction with docsBpiIpMulticastPrefixLength.")


class _DocsBpiIpMulticastPrefixLength_Type(Integer32):
    """Custom type docsBpiIpMulticastPrefixLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_DocsBpiIpMulticastPrefixLength_Type.__name__ = "Integer32"
_DocsBpiIpMulticastPrefixLength_Object = MibTableColumn
docsBpiIpMulticastPrefixLength = _DocsBpiIpMulticastPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 1, 1, 2),
    _DocsBpiIpMulticastPrefixLength_Type()
)
docsBpiIpMulticastPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsBpiIpMulticastPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiIpMulticastPrefixLength.setDescription("This object represents the IP multicast address prefix length for this row. The value of this object represents the length in bits of docsBpiIpMulticastAddress for multicast address comparisons, using big-endian ordering. An IP multicast address matches this row if the (docsBpiIpMulticastPrefixLength) most significant bits of the IP multicast address and of the (docsBpiIpMulticastAddress) are identical. This object is similar in usage to an IP address mask. The value 0 corresponds to IP address mask 0.0.0.0, the value 1 corresponds to IP address mask 128.0.0.0, the value 8 corresponds to IP address mask 255.0.0.0, and the value 32 corresponds to IP address mask 255.255.255.255.")


class _DocsBpiIpMulticastServiceId_Type(Integer32):
    """Custom type docsBpiIpMulticastServiceId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(8192, 16368),
    )


_DocsBpiIpMulticastServiceId_Type.__name__ = "Integer32"
_DocsBpiIpMulticastServiceId_Object = MibTableColumn
docsBpiIpMulticastServiceId = _DocsBpiIpMulticastServiceId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 1, 1, 3),
    _DocsBpiIpMulticastServiceId_Type()
)
docsBpiIpMulticastServiceId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsBpiIpMulticastServiceId.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiIpMulticastServiceId.setDescription("This object represents the multicast SID to be used in this IP multicast address prefix mapping entry.")
_DocsBpiIpMulticastMapControl_Type = RowStatus
_DocsBpiIpMulticastMapControl_Object = MibTableColumn
docsBpiIpMulticastMapControl = _DocsBpiIpMulticastMapControl_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 1, 1, 4),
    _DocsBpiIpMulticastMapControl_Type()
)
docsBpiIpMulticastMapControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsBpiIpMulticastMapControl.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiIpMulticastMapControl.setDescription("This object controls and reflects the IP multicast address prefix mapping entry. There is no restriction on the ability to change values in this row while the row is active.")
_DocsBpiMulticastAuthTable_Object = MibTable
docsBpiMulticastAuthTable = _DocsBpiMulticastAuthTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 2)
)
if mibBuilder.loadTexts:
    docsBpiMulticastAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiMulticastAuthTable.setDescription("This table describes the multicast SID authorization for each CM on each CMTS MAC interface.")
_DocsBpiMulticastAuthEntry_Object = MibTableRow
docsBpiMulticastAuthEntry = _DocsBpiMulticastAuthEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 2, 1)
)
docsBpiMulticastAuthEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-BPI-MIB", "docsBpiMulticastServiceId"),
    (0, "DOCS-BPI-MIB", "docsBpiMulticastCmMacAddress"),
)
if mibBuilder.loadTexts:
    docsBpiMulticastAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiMulticastAuthEntry.setDescription("Each entry contains objects describing the key authorization of one cable modem for one multicast SID for one CMTS MAC interface.")


class _DocsBpiMulticastServiceId_Type(Integer32):
    """Custom type docsBpiMulticastServiceId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(8192, 16368),
    )


_DocsBpiMulticastServiceId_Type.__name__ = "Integer32"
_DocsBpiMulticastServiceId_Object = MibTableColumn
docsBpiMulticastServiceId = _DocsBpiMulticastServiceId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 2, 1, 1),
    _DocsBpiMulticastServiceId_Type()
)
docsBpiMulticastServiceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsBpiMulticastServiceId.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiMulticastServiceId.setDescription("This object represents the multicast SID for authorization.")
_DocsBpiMulticastCmMacAddress_Type = MacAddress
_DocsBpiMulticastCmMacAddress_Object = MibTableColumn
docsBpiMulticastCmMacAddress = _DocsBpiMulticastCmMacAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 2, 1, 2),
    _DocsBpiMulticastCmMacAddress_Type()
)
docsBpiMulticastCmMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsBpiMulticastCmMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiMulticastCmMacAddress.setDescription("This object represents the MAC address of the CM to which the multicast SID authorization applies.")
_DocsBpiMulticastAuthControl_Type = RowStatus
_DocsBpiMulticastAuthControl_Object = MibTableColumn
docsBpiMulticastAuthControl = _DocsBpiMulticastAuthControl_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 1, 2, 4, 2, 1, 3),
    _DocsBpiMulticastAuthControl_Type()
)
docsBpiMulticastAuthControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsBpiMulticastAuthControl.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiMulticastAuthControl.setDescription("This object controls and reflects the CM authorization for each multicast SID. There is no restriction on the ability to change values in this row while the row is active.")
_DocsBpiNotification_ObjectIdentity = ObjectIdentity
docsBpiNotification = _DocsBpiNotification_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 2)
)
_DocsBpiConformance_ObjectIdentity = ObjectIdentity
docsBpiConformance = _DocsBpiConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 3)
)
_DocsBpiCompliances_ObjectIdentity = ObjectIdentity
docsBpiCompliances = _DocsBpiCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 3, 1)
)
_DocsBpiGroups_ObjectIdentity = ObjectIdentity
docsBpiGroups = _DocsBpiGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 3, 2)
)

# Managed Objects groups

docsBpiCmGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 3, 2, 1)
)
docsBpiCmGroup.setObjects(
      *(("DOCS-BPI-MIB", "docsBpiCmPrivacyEnable"),
        ("DOCS-BPI-MIB", "docsBpiCmPublicKey"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthState"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthKeySequenceNumber"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthExpires"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthReset"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthGraceTime"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKGraceTime"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthWaitTimeout"),
        ("DOCS-BPI-MIB", "docsBpiCmReauthWaitTimeout"),
        ("DOCS-BPI-MIB", "docsBpiCmOpWaitTimeout"),
        ("DOCS-BPI-MIB", "docsBpiCmRekeyWaitTimeout"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthRejectWaitTimeout"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthRequests"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthReplies"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthRejects"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthInvalids"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthRejectErrorCode"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthRejectErrorString"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthInvalidErrorCode"),
        ("DOCS-BPI-MIB", "docsBpiCmAuthInvalidErrorString"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKPrivacyEnable"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKState"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKExpiresOld"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKExpiresNew"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKKeyRequests"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKKeyReplies"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKKeyRejects"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKInvalids"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKAuthPends"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKKeyRejectErrorCode"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKKeyRejectErrorString"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKInvalidErrorCode"),
        ("DOCS-BPI-MIB", "docsBpiCmTEKInvalidErrorString"))
)
if mibBuilder.loadTexts:
    docsBpiCmGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmGroup.setDescription("This collection of objects provides CM BPI status and control.")

docsBpiCmtsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 3, 2, 2)
)
docsBpiCmtsGroup.setObjects(
      *(("DOCS-BPI-MIB", "docsBpiCmtsDefaultAuthLifetime"),
        ("DOCS-BPI-MIB", "docsBpiCmtsDefaultTEKLifetime"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthRequests"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthReplies"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthRejects"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthInvalids"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmPublicKey"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmKeySequenceNumber"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmExpires"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmLifetime"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmGraceTime"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmReset"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmRequests"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmReplies"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmRejects"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthCmInvalids"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthRejectErrorCode"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthRejectErrorString"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthInvalidErrorCode"),
        ("DOCS-BPI-MIB", "docsBpiCmtsAuthInvalidErrorString"),
        ("DOCS-BPI-MIB", "docsBpiCmtsTEKLifetime"),
        ("DOCS-BPI-MIB", "docsBpiCmtsTEKGraceTime"),
        ("DOCS-BPI-MIB", "docsBpiCmtsTEKExpiresOld"),
        ("DOCS-BPI-MIB", "docsBpiCmtsTEKExpiresNew"),
        ("DOCS-BPI-MIB", "docsBpiCmtsTEKReset"),
        ("DOCS-BPI-MIB", "docsBpiCmtsKeyRequests"),
        ("DOCS-BPI-MIB", "docsBpiCmtsKeyReplies"),
        ("DOCS-BPI-MIB", "docsBpiCmtsKeyRejects"),
        ("DOCS-BPI-MIB", "docsBpiCmtsTEKInvalids"),
        ("DOCS-BPI-MIB", "docsBpiCmtsKeyRejectErrorCode"),
        ("DOCS-BPI-MIB", "docsBpiCmtsKeyRejectErrorString"),
        ("DOCS-BPI-MIB", "docsBpiCmtsTEKInvalidErrorCode"),
        ("DOCS-BPI-MIB", "docsBpiCmtsTEKInvalidErrorString"),
        ("DOCS-BPI-MIB", "docsBpiIpMulticastServiceId"),
        ("DOCS-BPI-MIB", "docsBpiIpMulticastMapControl"),
        ("DOCS-BPI-MIB", "docsBpiMulticastAuthControl"))
)
if mibBuilder.loadTexts:
    docsBpiCmtsGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsBpiCmtsGroup.setDescription("This collection of objects provides CMTS BPI status and control.")

docsBpiObsoleteObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 3, 2, 3)
)
docsBpiObsoleteObjectsGroup.setObjects(
      *(("DOCS-BPI-MIB", "docsBpiCmtsDefaultAuthGraceTime"),
        ("DOCS-BPI-MIB", "docsBpiCmtsDefaultTEKGraceTime"))
)
if mibBuilder.loadTexts:
    docsBpiObsoleteObjectsGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsBpiObsoleteObjectsGroup.setDescription("This is a collection of obsolete BPI objects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsBpiBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 127, 5, 3, 1, 1)
)
docsBpiBasicCompliance.setObjects(
      *(("DOCS-BPI-MIB", "docsBpiCmGroup"),
        ("DOCS-BPI-MIB", "docsBpiCmtsGroup"))
)
if mibBuilder.loadTexts:
    docsBpiBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsBpiBasicCompliance.setDescription("This is the compliance statement for devices which implement the DOCSIS Baseline Privacy Interface.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-BPI-MIB",
    **{"docsBpiMIB": docsBpiMIB,
       "docsBpiMIBObjects": docsBpiMIBObjects,
       "docsBpiCmObjects": docsBpiCmObjects,
       "docsBpiCmBaseTable": docsBpiCmBaseTable,
       "docsBpiCmBaseEntry": docsBpiCmBaseEntry,
       "docsBpiCmPrivacyEnable": docsBpiCmPrivacyEnable,
       "docsBpiCmPublicKey": docsBpiCmPublicKey,
       "docsBpiCmAuthState": docsBpiCmAuthState,
       "docsBpiCmAuthKeySequenceNumber": docsBpiCmAuthKeySequenceNumber,
       "docsBpiCmAuthExpires": docsBpiCmAuthExpires,
       "docsBpiCmAuthReset": docsBpiCmAuthReset,
       "docsBpiCmAuthGraceTime": docsBpiCmAuthGraceTime,
       "docsBpiCmTEKGraceTime": docsBpiCmTEKGraceTime,
       "docsBpiCmAuthWaitTimeout": docsBpiCmAuthWaitTimeout,
       "docsBpiCmReauthWaitTimeout": docsBpiCmReauthWaitTimeout,
       "docsBpiCmOpWaitTimeout": docsBpiCmOpWaitTimeout,
       "docsBpiCmRekeyWaitTimeout": docsBpiCmRekeyWaitTimeout,
       "docsBpiCmAuthRejectWaitTimeout": docsBpiCmAuthRejectWaitTimeout,
       "docsBpiCmAuthRequests": docsBpiCmAuthRequests,
       "docsBpiCmAuthReplies": docsBpiCmAuthReplies,
       "docsBpiCmAuthRejects": docsBpiCmAuthRejects,
       "docsBpiCmAuthInvalids": docsBpiCmAuthInvalids,
       "docsBpiCmAuthRejectErrorCode": docsBpiCmAuthRejectErrorCode,
       "docsBpiCmAuthRejectErrorString": docsBpiCmAuthRejectErrorString,
       "docsBpiCmAuthInvalidErrorCode": docsBpiCmAuthInvalidErrorCode,
       "docsBpiCmAuthInvalidErrorString": docsBpiCmAuthInvalidErrorString,
       "docsBpiCmTEKTable": docsBpiCmTEKTable,
       "docsBpiCmTEKEntry": docsBpiCmTEKEntry,
       "docsBpiCmTEKPrivacyEnable": docsBpiCmTEKPrivacyEnable,
       "docsBpiCmTEKState": docsBpiCmTEKState,
       "docsBpiCmTEKExpiresOld": docsBpiCmTEKExpiresOld,
       "docsBpiCmTEKExpiresNew": docsBpiCmTEKExpiresNew,
       "docsBpiCmTEKKeyRequests": docsBpiCmTEKKeyRequests,
       "docsBpiCmTEKKeyReplies": docsBpiCmTEKKeyReplies,
       "docsBpiCmTEKKeyRejects": docsBpiCmTEKKeyRejects,
       "docsBpiCmTEKInvalids": docsBpiCmTEKInvalids,
       "docsBpiCmTEKAuthPends": docsBpiCmTEKAuthPends,
       "docsBpiCmTEKKeyRejectErrorCode": docsBpiCmTEKKeyRejectErrorCode,
       "docsBpiCmTEKKeyRejectErrorString": docsBpiCmTEKKeyRejectErrorString,
       "docsBpiCmTEKInvalidErrorCode": docsBpiCmTEKInvalidErrorCode,
       "docsBpiCmTEKInvalidErrorString": docsBpiCmTEKInvalidErrorString,
       "docsBpiCmtsObjects": docsBpiCmtsObjects,
       "docsBpiCmtsBaseTable": docsBpiCmtsBaseTable,
       "docsBpiCmtsBaseEntry": docsBpiCmtsBaseEntry,
       "docsBpiCmtsDefaultAuthLifetime": docsBpiCmtsDefaultAuthLifetime,
       "docsBpiCmtsDefaultTEKLifetime": docsBpiCmtsDefaultTEKLifetime,
       "docsBpiCmtsDefaultAuthGraceTime": docsBpiCmtsDefaultAuthGraceTime,
       "docsBpiCmtsDefaultTEKGraceTime": docsBpiCmtsDefaultTEKGraceTime,
       "docsBpiCmtsAuthRequests": docsBpiCmtsAuthRequests,
       "docsBpiCmtsAuthReplies": docsBpiCmtsAuthReplies,
       "docsBpiCmtsAuthRejects": docsBpiCmtsAuthRejects,
       "docsBpiCmtsAuthInvalids": docsBpiCmtsAuthInvalids,
       "docsBpiCmtsAuthTable": docsBpiCmtsAuthTable,
       "docsBpiCmtsAuthEntry": docsBpiCmtsAuthEntry,
       "docsBpiCmtsAuthCmMacAddress": docsBpiCmtsAuthCmMacAddress,
       "docsBpiCmtsAuthCmPublicKey": docsBpiCmtsAuthCmPublicKey,
       "docsBpiCmtsAuthCmKeySequenceNumber": docsBpiCmtsAuthCmKeySequenceNumber,
       "docsBpiCmtsAuthCmExpires": docsBpiCmtsAuthCmExpires,
       "docsBpiCmtsAuthCmLifetime": docsBpiCmtsAuthCmLifetime,
       "docsBpiCmtsAuthCmGraceTime": docsBpiCmtsAuthCmGraceTime,
       "docsBpiCmtsAuthCmReset": docsBpiCmtsAuthCmReset,
       "docsBpiCmtsAuthCmRequests": docsBpiCmtsAuthCmRequests,
       "docsBpiCmtsAuthCmReplies": docsBpiCmtsAuthCmReplies,
       "docsBpiCmtsAuthCmRejects": docsBpiCmtsAuthCmRejects,
       "docsBpiCmtsAuthCmInvalids": docsBpiCmtsAuthCmInvalids,
       "docsBpiCmtsAuthRejectErrorCode": docsBpiCmtsAuthRejectErrorCode,
       "docsBpiCmtsAuthRejectErrorString": docsBpiCmtsAuthRejectErrorString,
       "docsBpiCmtsAuthInvalidErrorCode": docsBpiCmtsAuthInvalidErrorCode,
       "docsBpiCmtsAuthInvalidErrorString": docsBpiCmtsAuthInvalidErrorString,
       "docsBpiCmtsTEKTable": docsBpiCmtsTEKTable,
       "docsBpiCmtsTEKEntry": docsBpiCmtsTEKEntry,
       "docsBpiCmtsTEKLifetime": docsBpiCmtsTEKLifetime,
       "docsBpiCmtsTEKGraceTime": docsBpiCmtsTEKGraceTime,
       "docsBpiCmtsTEKExpiresOld": docsBpiCmtsTEKExpiresOld,
       "docsBpiCmtsTEKExpiresNew": docsBpiCmtsTEKExpiresNew,
       "docsBpiCmtsTEKReset": docsBpiCmtsTEKReset,
       "docsBpiCmtsKeyRequests": docsBpiCmtsKeyRequests,
       "docsBpiCmtsKeyReplies": docsBpiCmtsKeyReplies,
       "docsBpiCmtsKeyRejects": docsBpiCmtsKeyRejects,
       "docsBpiCmtsTEKInvalids": docsBpiCmtsTEKInvalids,
       "docsBpiCmtsKeyRejectErrorCode": docsBpiCmtsKeyRejectErrorCode,
       "docsBpiCmtsKeyRejectErrorString": docsBpiCmtsKeyRejectErrorString,
       "docsBpiCmtsTEKInvalidErrorCode": docsBpiCmtsTEKInvalidErrorCode,
       "docsBpiCmtsTEKInvalidErrorString": docsBpiCmtsTEKInvalidErrorString,
       "docsBpiMulticastControl": docsBpiMulticastControl,
       "docsBpiIpMulticastMapTable": docsBpiIpMulticastMapTable,
       "docsBpiIpMulticastMapEntry": docsBpiIpMulticastMapEntry,
       "docsBpiIpMulticastAddress": docsBpiIpMulticastAddress,
       "docsBpiIpMulticastPrefixLength": docsBpiIpMulticastPrefixLength,
       "docsBpiIpMulticastServiceId": docsBpiIpMulticastServiceId,
       "docsBpiIpMulticastMapControl": docsBpiIpMulticastMapControl,
       "docsBpiMulticastAuthTable": docsBpiMulticastAuthTable,
       "docsBpiMulticastAuthEntry": docsBpiMulticastAuthEntry,
       "docsBpiMulticastServiceId": docsBpiMulticastServiceId,
       "docsBpiMulticastCmMacAddress": docsBpiMulticastCmMacAddress,
       "docsBpiMulticastAuthControl": docsBpiMulticastAuthControl,
       "docsBpiNotification": docsBpiNotification,
       "docsBpiConformance": docsBpiConformance,
       "docsBpiCompliances": docsBpiCompliances,
       "docsBpiBasicCompliance": docsBpiBasicCompliance,
       "docsBpiGroups": docsBpiGroups,
       "docsBpiCmGroup": docsBpiCmGroup,
       "docsBpiCmtsGroup": docsBpiCmtsGroup,
       "docsBpiObsoleteObjectsGroup": docsBpiObsoleteObjectsGroup}
)
