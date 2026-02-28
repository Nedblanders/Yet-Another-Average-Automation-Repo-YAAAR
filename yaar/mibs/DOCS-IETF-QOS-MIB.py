# SNMP MIB module (DOCS-IETF-QOS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-IETF-QOS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:26:01 2026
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

(DscpOrAny,) = mibBuilder.importSymbols(
    "DIFFSERV-DSCP-TC",
    "DscpOrAny")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 mib_2) = mibBuilder.importSymbols(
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
    "mib-2")

(DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

docsIetfQosMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 127)
)
if mibBuilder.loadTexts:
    docsIetfQosMIB.setRevisions(
        ("2006-01-23 00:00",)
    )
if mibBuilder.loadTexts:
    docsIetfQosMIB.setLastUpdated("200601230000Z")
if mibBuilder.loadTexts:
    docsIetfQosMIB.setOrganization("IETF IP over Cable Data Network (IPCDN) Working Group")
if mibBuilder.loadTexts:
    docsIetfQosMIB.setContactInfo(" Co-Author: Michael Patrick Postal: Motorola BCS 111 Locke Drive Marlborough, MA 01752-7214 U.S.A. Phone: +1 508 786 7563 E-mail: michael.patrick@motorola.com Co-Author: William Murwin Postal: Motorola BCS 111 Locke Drive Marlborough, MA 01752-7214 U.S.A. Phone: +1 508 786 7594 E-mail: w.murwin@motorola.com IETF IPCDN Working Group General Discussion: ipcdn@ietf.org Subscribe: http://www.ietf.org/mailman/listinfo/ipcdn Archive: ftp://ftp.ietf.org/ietf-mail-archive/ipcdn Co-chairs: Richard Woundy, Richard_Woundy@cable.comcast.com Jean-Francois Mule, jfm@cablelabs.com")
if mibBuilder.loadTexts:
    docsIetfQosMIB.setDescription("This is the management information for Quality Of Service (QOS) for DOCSIS 1.1 and 2.0. Copyright (C) The Internet Society (2006). This version of this MIB module is part of RFC 4323; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class DocsIetfQosRfMacIfDirection(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("downstream", 1),
          ("upstream", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicates a direction on an RF MAC interface. The value downstream(1) is from Cable Modem Termination System to Cable Modem. The value upstream(2) is from Cable Modem to Cable Modem Termination System."


class DocsIetfQosBitRate(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "The rate of traffic in unit of bits per second. Used to specify traffic rate for QOS."


class DocsIetfQosSchedulingType(TextualConvention, Integer32):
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
        *(("undefined", 1),
          ("bestEffort", 2),
          ("nonRealTimePollingService", 3),
          ("realTimePollingService", 4),
          ("unsolictedGrantServiceWithAD", 5),
          ("unsolictedGrantService", 6))
    )

    if mibBuilder.loadTexts:
        description = "The scheduling service provided by a CMTS for an upstream Service Flow. If the parameter is omitted from an upstream QOS Parameter Set, this object takes the value of bestEffort (2). This parameter must be reported as undefined (1) for downstream QOS Parameter Sets."


# MIB Managed Objects in the order of their OIDs

_DocsIetfQosNotifications_ObjectIdentity = ObjectIdentity
docsIetfQosNotifications = _DocsIetfQosNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 127, 0)
)
_DocsIetfQosMIBObjects_ObjectIdentity = ObjectIdentity
docsIetfQosMIBObjects = _DocsIetfQosMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 127, 1)
)
_DocsIetfQosPktClassTable_Object = MibTable
docsIetfQosPktClassTable = _DocsIetfQosPktClassTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1)
)
if mibBuilder.loadTexts:
    docsIetfQosPktClassTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassTable.setDescription("This table describes the packet classification configured on the CM or CMTS. The model is that a packet either received as input from an interface or transmitted for output on an interface may be compared against an ordered list of rules pertaining to the packet contents. Each rule is a row of this table. A matching rule provides a Service Flow ID to which the packet is classified. All rules need to match for a packet to match a classifier. The objects in this row correspond to a set of Classifier Encoding parameters in a DOCSIS MAC management message. The docsIetfQosPktClassBitMap indicates which particular parameters were present in the classifier as signaled in the DOCSIS message. If the referenced parameter was not present in the signaled DOCSIS 1.1 and 2.0 Classifier, the corresponding object in this row reports a value as specified in the DESCRIPTION section.")
_DocsIetfQosPktClassEntry_Object = MibTableRow
docsIetfQosPktClassEntry = _DocsIetfQosPktClassEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1)
)
docsIetfQosPktClassEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowId"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosPktClassId"),
)
if mibBuilder.loadTexts:
    docsIetfQosPktClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassEntry.setDescription("An entry in this table provides a single packet classifier rule. The index ifIndex is an ifType of docsCableMaclayer(127).")


class _DocsIetfQosPktClassId_Type(Unsigned32):
    """Custom type docsIetfQosPktClassId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DocsIetfQosPktClassId_Type.__name__ = "Unsigned32"
_DocsIetfQosPktClassId_Object = MibTableColumn
docsIetfQosPktClassId = _DocsIetfQosPktClassId_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 1),
    _DocsIetfQosPktClassId_Type()
)
docsIetfQosPktClassId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosPktClassId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassId.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.3.2")
if mibBuilder.loadTexts:
    docsIetfQosPktClassId.setDescription("Index assigned to packet classifier entry by the CMTS, which is unique per Service Flow.")
_DocsIetfQosPktClassDirection_Type = DocsIetfQosRfMacIfDirection
_DocsIetfQosPktClassDirection_Object = MibTableColumn
docsIetfQosPktClassDirection = _DocsIetfQosPktClassDirection_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 2),
    _DocsIetfQosPktClassDirection_Type()
)
docsIetfQosPktClassDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDirection.setDescription("Indicates the direction to which the classifier is applied.")


class _DocsIetfQosPktClassPriority_Type(Integer32):
    """Custom type docsIetfQosPktClassPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIetfQosPktClassPriority_Type.__name__ = "Integer32"
_DocsIetfQosPktClassPriority_Object = MibTableColumn
docsIetfQosPktClassPriority = _DocsIetfQosPktClassPriority_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 3),
    _DocsIetfQosPktClassPriority_Type()
)
docsIetfQosPktClassPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassPriority.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassPriority.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.3.5")
if mibBuilder.loadTexts:
    docsIetfQosPktClassPriority.setDescription("The value specifies the order of evaluation of the classifiers. The higher the value, the higher the priority. The value of 0 is used as default in provisioned Service Flows Classifiers. The default value of 64 is used for dynamic Service Flow Classifiers. If the referenced parameter is not present in a classifier, this object reports the default value as defined above.")


class _DocsIetfQosPktClassIpTosLow_Type(OctetString):
    """Custom type docsIetfQosPktClassIpTosLow based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsIetfQosPktClassIpTosLow_Type.__name__ = "OctetString"
_DocsIetfQosPktClassIpTosLow_Object = MibTableColumn
docsIetfQosPktClassIpTosLow = _DocsIetfQosPktClassIpTosLow_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 4),
    _DocsIetfQosPktClassIpTosLow_Type()
)
docsIetfQosPktClassIpTosLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosLow.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosLow.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.1")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosLow.setDescription("The low value of a range of TOS byte values. If the referenced parameter is not present in a classifier, this object reports the value of 0. The IP TOS octet, as originally defined in RFC 791, has been superseded by the 6-bit Differentiated Services Field (DSField, RFC 3260) and the 2-bit Explicit Congestion Notification Field (ECN field, RFC 3168). This object is defined as an 8-bit octet as per the DOCSIS Specification for packet classification.")


class _DocsIetfQosPktClassIpTosHigh_Type(OctetString):
    """Custom type docsIetfQosPktClassIpTosHigh based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsIetfQosPktClassIpTosHigh_Type.__name__ = "OctetString"
_DocsIetfQosPktClassIpTosHigh_Object = MibTableColumn
docsIetfQosPktClassIpTosHigh = _DocsIetfQosPktClassIpTosHigh_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 5),
    _DocsIetfQosPktClassIpTosHigh_Type()
)
docsIetfQosPktClassIpTosHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosHigh.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosHigh.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.1")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosHigh.setDescription("The 8-bit high value of a range of TOS byte values. If the referenced parameter is not present in a classifier, this object reports the value of 0. The IP TOS octet as originally defined in RFC 791 has been superseded by the 6-bit Differentiated Services Field (DSField, RFC 3260) and the 2-bit Explicit Congestion Notification Field (ECN field, RFC 3168). This object is defined as an 8-bit octet as defined by the DOCSIS Specification for packet classification.")


class _DocsIetfQosPktClassIpTosMask_Type(OctetString):
    """Custom type docsIetfQosPktClassIpTosMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsIetfQosPktClassIpTosMask_Type.__name__ = "OctetString"
_DocsIetfQosPktClassIpTosMask_Object = MibTableColumn
docsIetfQosPktClassIpTosMask = _DocsIetfQosPktClassIpTosMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 6),
    _DocsIetfQosPktClassIpTosMask_Type()
)
docsIetfQosPktClassIpTosMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.1")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpTosMask.setDescription("The mask value is bitwise ANDed with TOS byte in an IP packet, and this value is used for range checking of TosLow and TosHigh. If the referenced parameter is not present in a classifier, this object reports the value of 0. The IP TOS octet as originally defined in RFC 791 has been superseded by the 6-bit Differentiated Services Field (DSField, RFC 3260) and the 2-bit Explicit Congestion Notification Field (ECN field, RFC 3168). This object is defined as an 8-bit octet per the DOCSIS Specification for packet classification.")


class _DocsIetfQosPktClassIpProtocol_Type(Integer32):
    """Custom type docsIetfQosPktClassIpProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 258),
    )


_DocsIetfQosPktClassIpProtocol_Type.__name__ = "Integer32"
_DocsIetfQosPktClassIpProtocol_Object = MibTableColumn
docsIetfQosPktClassIpProtocol = _DocsIetfQosPktClassIpProtocol_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 7),
    _DocsIetfQosPktClassIpProtocol_Type()
)
docsIetfQosPktClassIpProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpProtocol.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpProtocol.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.2")
if mibBuilder.loadTexts:
    docsIetfQosPktClassIpProtocol.setDescription("This object indicates the value of the IP Protocol field required for IP packets to match this rule. The value 256 matches traffic with any IP Protocol value. The value 257 by convention matches both TCP and UDP. If the referenced parameter is not present in a classifier, this object reports the value of 258.")
_DocsIetfQosPktClassInetAddressType_Type = InetAddressType
_DocsIetfQosPktClassInetAddressType_Object = MibTableColumn
docsIetfQosPktClassInetAddressType = _DocsIetfQosPktClassInetAddressType_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 8),
    _DocsIetfQosPktClassInetAddressType_Type()
)
docsIetfQosPktClassInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetAddressType.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.3")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetAddressType.setDescription("The type of the Internet address for docsIetfQosPktClassInetSourceAddr, docsIetfQosPktClassInetSourceMask, docsIetfQosPktClassInetDestAddr, and docsIetfQosPktClassInetDestMask. If the referenced parameter is not present in a classifier, this object reports the value of ipv4(1).")
_DocsIetfQosPktClassInetSourceAddr_Type = InetAddress
_DocsIetfQosPktClassInetSourceAddr_Object = MibTableColumn
docsIetfQosPktClassInetSourceAddr = _DocsIetfQosPktClassInetSourceAddr_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 9),
    _DocsIetfQosPktClassInetSourceAddr_Type()
)
docsIetfQosPktClassInetSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetSourceAddr.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.3")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetSourceAddr.setDescription("This object specifies the value of the IP Source Address required for packets to match this rule. An IP packet matches the rule when the packet IP Source Address bitwise ANDed with the docsIetfQosPktClassInetSourceMask value equals the docsIetfQosPktClassInetSourceAddr value. The address type of this object is specified by docsIetfQosPktClassInetAddressType. If the referenced parameter is not present in a classifier, this object reports the value of '00000000'H.")
_DocsIetfQosPktClassInetSourceMask_Type = InetAddress
_DocsIetfQosPktClassInetSourceMask_Object = MibTableColumn
docsIetfQosPktClassInetSourceMask = _DocsIetfQosPktClassInetSourceMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 10),
    _DocsIetfQosPktClassInetSourceMask_Type()
)
docsIetfQosPktClassInetSourceMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetSourceMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.4")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetSourceMask.setDescription("This object specifies which bits of a packet's IP Source Address are compared to match this rule. An IP packet matches the rule when the packet source address bitwise ANDed with the docsIetfQosPktClassInetSourceMask value equals the docsIetfQosIpPktClassInetSourceAddr value. The address type of this object is specified by docsIetfQosPktClassInetAddressType. If the referenced parameter is not present in a classifier, this object reports the value of 'FFFFFFFF'H.")
_DocsIetfQosPktClassInetDestAddr_Type = InetAddress
_DocsIetfQosPktClassInetDestAddr_Object = MibTableColumn
docsIetfQosPktClassInetDestAddr = _DocsIetfQosPktClassInetDestAddr_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 11),
    _DocsIetfQosPktClassInetDestAddr_Type()
)
docsIetfQosPktClassInetDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetDestAddr.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.5")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetDestAddr.setDescription("This object specifies the value of the IP Destination Address required for packets to match this rule. An IP packet matches the rule when the packet IP Destination Address bitwise ANDed with the docsIetfQosPktClassInetDestMask value equals the docsIetfQosPktClassInetDestAddr value. The address type of this object is specified by docsIetfQosPktClassInetAddressType. If the referenced parameter is not present in a classifier, this object reports the value of '00000000'H.")
_DocsIetfQosPktClassInetDestMask_Type = InetAddress
_DocsIetfQosPktClassInetDestMask_Object = MibTableColumn
docsIetfQosPktClassInetDestMask = _DocsIetfQosPktClassInetDestMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 12),
    _DocsIetfQosPktClassInetDestMask_Type()
)
docsIetfQosPktClassInetDestMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetDestMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetDestMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.6")
if mibBuilder.loadTexts:
    docsIetfQosPktClassInetDestMask.setDescription("This object specifies which bits of a packet's IP Destination Address are compared to match this rule. An IP packet matches the rule when the packet destination address bitwise ANDed with the docsIetfQosPktClassInetDestMask value equals the docsIetfQosIpPktClassInetDestAddr value. The address type of this object is specified by docsIetfQosPktClassInetAddressType. If the referenced parameter is not present in a classifier, this object reports the value of 'FFFFFFFF'H.")
_DocsIetfQosPktClassSourcePortStart_Type = InetPortNumber
_DocsIetfQosPktClassSourcePortStart_Object = MibTableColumn
docsIetfQosPktClassSourcePortStart = _DocsIetfQosPktClassSourcePortStart_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 13),
    _DocsIetfQosPktClassSourcePortStart_Type()
)
docsIetfQosPktClassSourcePortStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourcePortStart.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourcePortStart.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.7")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourcePortStart.setDescription("This object specifies the low-end inclusive range of TCP/UDP source port numbers to which a packet is compared. This object is irrelevant for non-TCP/UDP IP packets. If the referenced parameter is not present in a classifier, this object reports the value of 0.")
_DocsIetfQosPktClassSourcePortEnd_Type = InetPortNumber
_DocsIetfQosPktClassSourcePortEnd_Object = MibTableColumn
docsIetfQosPktClassSourcePortEnd = _DocsIetfQosPktClassSourcePortEnd_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 14),
    _DocsIetfQosPktClassSourcePortEnd_Type()
)
docsIetfQosPktClassSourcePortEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourcePortEnd.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourcePortEnd.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.8")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourcePortEnd.setDescription("This object specifies the high-end inclusive range of TCP/UDP source port numbers to which a packet is compared. This object is irrelevant for non-TCP/UDP IP packets. If the referenced parameter is not present in a classifier, this object reports the value of 65535.")
_DocsIetfQosPktClassDestPortStart_Type = InetPortNumber
_DocsIetfQosPktClassDestPortStart_Object = MibTableColumn
docsIetfQosPktClassDestPortStart = _DocsIetfQosPktClassDestPortStart_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 15),
    _DocsIetfQosPktClassDestPortStart_Type()
)
docsIetfQosPktClassDestPortStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestPortStart.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestPortStart.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.9")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestPortStart.setDescription("This object specifies the low-end inclusive range of TCP/UDP destination port numbers to which a packet is compared. If the referenced parameter is not present in a classifier, this object reports the value of 0.")
_DocsIetfQosPktClassDestPortEnd_Type = InetPortNumber
_DocsIetfQosPktClassDestPortEnd_Object = MibTableColumn
docsIetfQosPktClassDestPortEnd = _DocsIetfQosPktClassDestPortEnd_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 16),
    _DocsIetfQosPktClassDestPortEnd_Type()
)
docsIetfQosPktClassDestPortEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestPortEnd.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestPortEnd.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.5.10")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestPortEnd.setDescription("This object specifies the high-end inclusive range of TCP/UDP destination port numbers to which a packet is compared. If the referenced parameter is not present in a classifier, this object reports the value of 65535.")
_DocsIetfQosPktClassDestMacAddr_Type = MacAddress
_DocsIetfQosPktClassDestMacAddr_Object = MibTableColumn
docsIetfQosPktClassDestMacAddr = _DocsIetfQosPktClassDestMacAddr_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 17),
    _DocsIetfQosPktClassDestMacAddr_Type()
)
docsIetfQosPktClassDestMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestMacAddr.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.6.1")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestMacAddr.setDescription("An Ethernet packet matches an entry when its destination MAC address bitwise ANDed with docsIetfQosPktClassDestMacMask equals the value of docsIetfQosPktClassDestMacAddr. If the referenced parameter is not present in a classifier, this object reports the value of '000000000000'H.")
_DocsIetfQosPktClassDestMacMask_Type = MacAddress
_DocsIetfQosPktClassDestMacMask_Object = MibTableColumn
docsIetfQosPktClassDestMacMask = _DocsIetfQosPktClassDestMacMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 18),
    _DocsIetfQosPktClassDestMacMask_Type()
)
docsIetfQosPktClassDestMacMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestMacMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestMacMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.6.1")
if mibBuilder.loadTexts:
    docsIetfQosPktClassDestMacMask.setDescription("An Ethernet packet matches an entry when its destination MAC address bitwise ANDed with docsIetfQosPktClassDestMacMask equals the value of docsIetfQosPktClassDestMacAddr. If the referenced parameter is not present in a classifier, this object reports the value of '000000000000'H.")
_DocsIetfQosPktClassSourceMacAddr_Type = MacAddress
_DocsIetfQosPktClassSourceMacAddr_Object = MibTableColumn
docsIetfQosPktClassSourceMacAddr = _DocsIetfQosPktClassSourceMacAddr_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 19),
    _DocsIetfQosPktClassSourceMacAddr_Type()
)
docsIetfQosPktClassSourceMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourceMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourceMacAddr.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.6.2")
if mibBuilder.loadTexts:
    docsIetfQosPktClassSourceMacAddr.setDescription("An Ethernet packet matches this entry when its source MAC address equals the value of this object. If the referenced parameter is not present in a classifier, this object reports the value of 'FFFFFFFFFFFF'H.")


class _DocsIetfQosPktClassEnetProtocolType_Type(Integer32):
    """Custom type docsIetfQosPktClassEnetProtocolType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("ethertype", 1),
          ("dsap", 2),
          ("mac", 3),
          ("all", 4))
    )


_DocsIetfQosPktClassEnetProtocolType_Type.__name__ = "Integer32"
_DocsIetfQosPktClassEnetProtocolType_Object = MibTableColumn
docsIetfQosPktClassEnetProtocolType = _DocsIetfQosPktClassEnetProtocolType_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 20),
    _DocsIetfQosPktClassEnetProtocolType_Type()
)
docsIetfQosPktClassEnetProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassEnetProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassEnetProtocolType.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.6.3")
if mibBuilder.loadTexts:
    docsIetfQosPktClassEnetProtocolType.setDescription("This object indicates the format of the layer 3 protocol ID in the Ethernet packet. A value of none(0) means that the rule does not use the layer 3 protocol type as a matching criteria. A value of ethertype(1) means that the rule applies only to frames that contain an EtherType value. Ethertype values are contained in packets using the Dec-Intel-Xerox (DIX) encapsulation or the RFC1042 Sub-Network Access Protocol (SNAP) encapsulation formats. A value of dsap(2) means that the rule applies only to frames using the IEEE802.3 encapsulation format with a Destination Service Access Point (DSAP) other than 0xAA (which is reserved for SNAP). A value of mac(3) means that the rule applies only to MAC management messages for MAC management messages. A value of all(4) means that the rule matches all Ethernet packets. If the Ethernet frame contains an 802.1P/Q Tag header (i.e., EtherType 0x8100), this object applies to the embedded EtherType field within the 802.1P/Q header. If the referenced parameter is not present in a classifier, this object reports the value of 0.")


class _DocsIetfQosPktClassEnetProtocol_Type(Integer32):
    """Custom type docsIetfQosPktClassEnetProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosPktClassEnetProtocol_Type.__name__ = "Integer32"
_DocsIetfQosPktClassEnetProtocol_Object = MibTableColumn
docsIetfQosPktClassEnetProtocol = _DocsIetfQosPktClassEnetProtocol_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 21),
    _DocsIetfQosPktClassEnetProtocol_Type()
)
docsIetfQosPktClassEnetProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassEnetProtocol.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassEnetProtocol.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.6.3")
if mibBuilder.loadTexts:
    docsIetfQosPktClassEnetProtocol.setDescription("If docsIetfQosEthPktClassProtocolType is none(0), this object is ignored when considering whether a packet matches the current rule. If dosQosPktClassEnetProtocolType is ethertype(1), this object gives the 16-bit value of the EtherType that the packet must match in order to match the rule. If docsIetfQosPktClassEnetProtocolType is dsap(2), the lower 8 bits of this object's value must match the DSAP byte of the packet in order to match the rule. If docsIetfQosPktClassEnetProtocolType is mac(3), the lower 8 bits of this object's value represent a lower bound (inclusive) of MAC management message type codes matched, and the upper 8 bits represent the upper bound (inclusive) of matched MAC message type codes. Certain message type codes are excluded from matching, as specified in the reference. If the Ethernet frame contains an 802.1P/Q Tag header (i.e., EtherType 0x8100), this object applies to the embedded EtherType field within the 802.1P/Q header. If the referenced parameter is not present in the classifier, the value of this object is reported as 0.")


class _DocsIetfQosPktClassUserPriLow_Type(Integer32):
    """Custom type docsIetfQosPktClassUserPriLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsIetfQosPktClassUserPriLow_Type.__name__ = "Integer32"
_DocsIetfQosPktClassUserPriLow_Object = MibTableColumn
docsIetfQosPktClassUserPriLow = _DocsIetfQosPktClassUserPriLow_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 22),
    _DocsIetfQosPktClassUserPriLow_Type()
)
docsIetfQosPktClassUserPriLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassUserPriLow.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassUserPriLow.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.7.1")
if mibBuilder.loadTexts:
    docsIetfQosPktClassUserPriLow.setDescription("This object applies only to Ethernet frames using the 802.1P/Q tag header (indicated with EtherType 0x8100). Such frames include a 16-bit Tag that contains a 3-bit Priority field and a 12-bit VLAN number. Tagged Ethernet packets must have a 3-bit Priority field within the range of docsIetfQosPktClassPriLow to docsIetfQosPktClassPriHigh in order to match this rule. If the referenced parameter is not present in the classifier, the value of this object is reported as 0.")


class _DocsIetfQosPktClassUserPriHigh_Type(Integer32):
    """Custom type docsIetfQosPktClassUserPriHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsIetfQosPktClassUserPriHigh_Type.__name__ = "Integer32"
_DocsIetfQosPktClassUserPriHigh_Object = MibTableColumn
docsIetfQosPktClassUserPriHigh = _DocsIetfQosPktClassUserPriHigh_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 23),
    _DocsIetfQosPktClassUserPriHigh_Type()
)
docsIetfQosPktClassUserPriHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassUserPriHigh.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassUserPriHigh.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.7.1")
if mibBuilder.loadTexts:
    docsIetfQosPktClassUserPriHigh.setDescription("This object applies only to Ethernet frames using the 802.1P/Qtag header (indicated with EtherType 0x8100). Such frames include a 16-bit Tag that contains a 3-bit Priority field and a 12-bit VLAN number. Tagged Ethernet packets must have a 3-bit Priority field within the range of docsIetfQosPktClassPriLow to docsIetfQosPktClassPriHigh in order to match this rule. If the referenced parameter is not present in the classifier, the value of this object is reported as 7.")


class _DocsIetfQosPktClassVlanId_Type(Integer32):
    """Custom type docsIetfQosPktClassVlanId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4094),
    )


_DocsIetfQosPktClassVlanId_Type.__name__ = "Integer32"
_DocsIetfQosPktClassVlanId_Object = MibTableColumn
docsIetfQosPktClassVlanId = _DocsIetfQosPktClassVlanId_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 24),
    _DocsIetfQosPktClassVlanId_Type()
)
docsIetfQosPktClassVlanId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassVlanId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassVlanId.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.7.2")
if mibBuilder.loadTexts:
    docsIetfQosPktClassVlanId.setDescription("This object applies only to Ethernet frames using the 802.1P/Q tag header. Tagged packets must have a VLAN Identifier that matches the value in order to match the rule. If the referenced parameter is not present in the classifier, the value of this object is reported as 0.")
_DocsIetfQosPktClassStateActive_Type = TruthValue
_DocsIetfQosPktClassStateActive_Object = MibTableColumn
docsIetfQosPktClassStateActive = _DocsIetfQosPktClassStateActive_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 25),
    _DocsIetfQosPktClassStateActive_Type()
)
docsIetfQosPktClassStateActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassStateActive.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassStateActive.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.3.6")
if mibBuilder.loadTexts:
    docsIetfQosPktClassStateActive.setDescription("This object indicates whether or not the classifier is enabled to classify packets to a Service Flow. If the referenced parameter is not present in the classifier, the value of this object is reported as true(1).")
_DocsIetfQosPktClassPkts_Type = Counter64
_DocsIetfQosPktClassPkts_Object = MibTableColumn
docsIetfQosPktClassPkts = _DocsIetfQosPktClassPkts_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 26),
    _DocsIetfQosPktClassPkts_Type()
)
docsIetfQosPktClassPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassPkts.setDescription("This object counts the number of packets that have been classified using this entry. This includes all packets delivered to a Service Flow maximum rate policing function, whether or not that function drops the packets. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")


class _DocsIetfQosPktClassBitMap_Type(Bits):
    """Custom type docsIetfQosPktClassBitMap based on Bits"""
    namedValues = NamedValues(
        *(("rulePriority", 0),
          ("activationState", 1),
          ("ipTos", 2),
          ("ipProtocol", 3),
          ("ipSourceAddr", 4),
          ("ipSourceMask", 5),
          ("ipDestAddr", 6),
          ("ipDestMask", 7),
          ("sourcePortStart", 8),
          ("sourcePortEnd", 9),
          ("destPortStart", 10),
          ("destPortEnd", 11),
          ("destMac", 12),
          ("sourceMac", 13),
          ("ethertype", 14),
          ("userPri", 15),
          ("vlanId", 16))
    )

_DocsIetfQosPktClassBitMap_Type.__name__ = "Bits"
_DocsIetfQosPktClassBitMap_Object = MibTableColumn
docsIetfQosPktClassBitMap = _DocsIetfQosPktClassBitMap_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 1, 1, 27),
    _DocsIetfQosPktClassBitMap_Type()
)
docsIetfQosPktClassBitMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPktClassBitMap.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPktClassBitMap.setDescription("This object indicates which parameter encodings were actually present in the DOCSIS packet classifier encoding signaled in the DOCSIS message that created or modified the classifier. Note that Dynamic Service Change messages have replace semantics, so that all non-default parameters must be present whether the classifier is being created or changed. A bit of this object is set to 1 if the parameter indicated by the comment was present in the classifier encoding, and to 0 otherwise. Note that BITS are encoded most significant bit first, so that if, for example, bits 6 and 7 are set, this object is encoded as the octet string '030000'H.")
_DocsIetfQosParamSetTable_Object = MibTable
docsIetfQosParamSetTable = _DocsIetfQosParamSetTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2)
)
if mibBuilder.loadTexts:
    docsIetfQosParamSetTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTable.setDescription("This table describes the set of DOCSIS 1.1 and 2.0 QOS parameters defined in a managed device. The ifIndex index specifies a DOCSIS MAC Domain. The docsIetfQosServiceFlowId index specifies a particular Service Flow. The docsIetfQosParamSetType index indicates whether the active, admitted, or provisioned QOS Parameter Set is being described by the row. Only the QOS Parameter Sets of DOCSIS 1.1 and 2.0 Service Flows are represented in this table. DOCSIS 1.0 QOS service profiles are not represented in this table. Each row corresponds to a DOCSIS QOS Parameter Set as signaled via DOCSIS MAC management messages. Each object in the row corresponds to one or part of one DOCSIS 1.1 Service Flow Encoding. The docsIetfQosParamSetBitMap object in the row indicates which particular parameters were signaled in the original registration or dynamic service request message that created the QOS Parameter Set. In many cases, even if a QOS Parameter Set parameter was not signaled, the DOCSIS specification calls for a default value to be used. That default value is reported as the value of the corresponding object in this row. Many objects are not applicable, depending on the Service Flow direction or upstream scheduling type. The object value reported in this case is specified in the DESCRIPTION clause.")
_DocsIetfQosParamSetEntry_Object = MibTableRow
docsIetfQosParamSetEntry = _DocsIetfQosParamSetEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1)
)
docsIetfQosParamSetEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowId"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosParamSetType"),
)
if mibBuilder.loadTexts:
    docsIetfQosParamSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetEntry.setDescription("A unique set of QOS parameters.")
_DocsIetfQosParamSetServiceClassName_Type = SnmpAdminString
_DocsIetfQosParamSetServiceClassName_Object = MibTableColumn
docsIetfQosParamSetServiceClassName = _DocsIetfQosParamSetServiceClassName_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 1),
    _DocsIetfQosParamSetServiceClassName_Type()
)
docsIetfQosParamSetServiceClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetServiceClassName.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetServiceClassName.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.3.4")
if mibBuilder.loadTexts:
    docsIetfQosParamSetServiceClassName.setDescription("Refers to the Service Class Name from which the parameter set values were derived. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is a zero-length string.")


class _DocsIetfQosParamSetPriority_Type(Integer32):
    """Custom type docsIetfQosParamSetPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsIetfQosParamSetPriority_Type.__name__ = "Integer32"
_DocsIetfQosParamSetPriority_Object = MibTableColumn
docsIetfQosParamSetPriority = _DocsIetfQosParamSetPriority_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 2),
    _DocsIetfQosParamSetPriority_Type()
)
docsIetfQosParamSetPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetPriority.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetPriority.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.5.1")
if mibBuilder.loadTexts:
    docsIetfQosParamSetPriority.setDescription("The relative priority of a Service Flow. Higher numbers indicate higher priority. This priority should only be used to differentiate Service Flow from identical parameter sets. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0. If the parameter is not applicable, the reported value is 0.")
_DocsIetfQosParamSetMaxTrafficRate_Type = DocsIetfQosBitRate
_DocsIetfQosParamSetMaxTrafficRate_Object = MibTableColumn
docsIetfQosParamSetMaxTrafficRate = _DocsIetfQosParamSetMaxTrafficRate_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 3),
    _DocsIetfQosParamSetMaxTrafficRate_Type()
)
docsIetfQosParamSetMaxTrafficRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxTrafficRate.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxTrafficRate.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.5.2")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxTrafficRate.setDescription("Maximum sustained traffic rate allowed for this Service Flow in bits/sec. Must count all MAC frame data PDU from the bytes following the MAC header HCS to the end of the CRC. The number of bytes forwarded is limited during any time interval. The value 0 means no maximum traffic rate is enforced. This object applies to both upstream and downstream Service Flows. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0. If the parameter is not applicable, it is reported as 0.")
_DocsIetfQosParamSetMaxTrafficBurst_Type = Unsigned32
_DocsIetfQosParamSetMaxTrafficBurst_Object = MibTableColumn
docsIetfQosParamSetMaxTrafficBurst = _DocsIetfQosParamSetMaxTrafficBurst_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 4),
    _DocsIetfQosParamSetMaxTrafficBurst_Type()
)
docsIetfQosParamSetMaxTrafficBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxTrafficBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxTrafficBurst.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.5.3")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxTrafficBurst.setDescription("Specifies the token bucket size in bytes for this parameter set. The value is calculated from the byte following the MAC header HCS to the end of the CRC. This object is applied in conjunction with docsIetfQosParamSetMaxTrafficRate to calculate maximum sustained traffic rate. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object for scheduling types bestEffort (2), nonRealTimePollingService(3), and realTimePollingService(4) is 3044. If this parameter is not applicable, it is reported as 0. ")
_DocsIetfQosParamSetMinReservedRate_Type = DocsIetfQosBitRate
_DocsIetfQosParamSetMinReservedRate_Object = MibTableColumn
docsIetfQosParamSetMinReservedRate = _DocsIetfQosParamSetMinReservedRate_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 5),
    _DocsIetfQosParamSetMinReservedRate_Type()
)
docsIetfQosParamSetMinReservedRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMinReservedRate.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMinReservedRate.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.5.4")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMinReservedRate.setDescription("Specifies the guaranteed minimum rate in bits/sec for this parameter set. The value is calculated from the byte following the MAC header HCS to the end of the CRC. The default value of 0 means that no bandwidth is reserved. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0. If the parameter is not applicable, it is reported as 0.")


class _DocsIetfQosParamSetMinReservedPkt_Type(Integer32):
    """Custom type docsIetfQosParamSetMinReservedPkt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosParamSetMinReservedPkt_Type.__name__ = "Integer32"
_DocsIetfQosParamSetMinReservedPkt_Object = MibTableColumn
docsIetfQosParamSetMinReservedPkt = _DocsIetfQosParamSetMinReservedPkt_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 6),
    _DocsIetfQosParamSetMinReservedPkt_Type()
)
docsIetfQosParamSetMinReservedPkt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMinReservedPkt.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMinReservedPkt.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.5.5")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMinReservedPkt.setDescription("Specifies an assumed minimum packet size in bytes for which the docsIetfQosParamSetMinReservedRate will be provided. The value is calculated from the byte following the MAC header HCS to the end of the CRC. If the referenced parameter is omitted from a DOCSIS QOS parameter set, the default value is CMTS implementation dependent. In this case, the CMTS reports the default value it is using, and the CM reports a value of 0. If the referenced parameter is not applicable to the direction or scheduling type of the Service Flow, both CMTS and CM report this object's value as 0.")


class _DocsIetfQosParamSetActiveTimeout_Type(Integer32):
    """Custom type docsIetfQosParamSetActiveTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosParamSetActiveTimeout_Type.__name__ = "Integer32"
_DocsIetfQosParamSetActiveTimeout_Object = MibTableColumn
docsIetfQosParamSetActiveTimeout = _DocsIetfQosParamSetActiveTimeout_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 7),
    _DocsIetfQosParamSetActiveTimeout_Type()
)
docsIetfQosParamSetActiveTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetActiveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetActiveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfQosParamSetActiveTimeout.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.5.6")
if mibBuilder.loadTexts:
    docsIetfQosParamSetActiveTimeout.setDescription("Specifies the maximum duration in seconds that resources remain unused on an active service flow before CMTS signals that both active and admitted parameters set are null. The default value of 0 signifies an infinite amount of time. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0.")


class _DocsIetfQosParamSetAdmittedTimeout_Type(Integer32):
    """Custom type docsIetfQosParamSetAdmittedTimeout based on Integer32"""
    defaultValue = 200

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosParamSetAdmittedTimeout_Type.__name__ = "Integer32"
_DocsIetfQosParamSetAdmittedTimeout_Object = MibTableColumn
docsIetfQosParamSetAdmittedTimeout = _DocsIetfQosParamSetAdmittedTimeout_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 8),
    _DocsIetfQosParamSetAdmittedTimeout_Type()
)
docsIetfQosParamSetAdmittedTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetAdmittedTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetAdmittedTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfQosParamSetAdmittedTimeout.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.5.7")
if mibBuilder.loadTexts:
    docsIetfQosParamSetAdmittedTimeout.setDescription("Specifies the maximum duration in seconds that resources remain in admitted state before resources must be released. The value of 0 signifies an infinite amount of time. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 200. ")


class _DocsIetfQosParamSetMaxConcatBurst_Type(Integer32):
    """Custom type docsIetfQosParamSetMaxConcatBurst based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosParamSetMaxConcatBurst_Type.__name__ = "Integer32"
_DocsIetfQosParamSetMaxConcatBurst_Object = MibTableColumn
docsIetfQosParamSetMaxConcatBurst = _DocsIetfQosParamSetMaxConcatBurst_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 9),
    _DocsIetfQosParamSetMaxConcatBurst_Type()
)
docsIetfQosParamSetMaxConcatBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxConcatBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxConcatBurst.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.1")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxConcatBurst.setDescription("Specifies the maximum concatenated burst in bytes that an upstream Service Flow is allowed. The value is calculated from the FC byte of the Concatenation MAC Header to the last CRC byte in of the last concatenated MAC frame, inclusive. The value of 0 specifies no maximum burst. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object for scheduling types bestEffort(2), nonRealTimePollingService(3), and realTimePollingService(4) is 1522. If the parameter is not applicable, this object's value is reported as 0.")
_DocsIetfQosParamSetSchedulingType_Type = DocsIetfQosSchedulingType
_DocsIetfQosParamSetSchedulingType_Object = MibTableColumn
docsIetfQosParamSetSchedulingType = _DocsIetfQosParamSetSchedulingType_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 10),
    _DocsIetfQosParamSetSchedulingType_Type()
)
docsIetfQosParamSetSchedulingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetSchedulingType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetSchedulingType.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.2")
if mibBuilder.loadTexts:
    docsIetfQosParamSetSchedulingType.setDescription("Specifies the upstream scheduling service used for upstream Service Flow. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set of an upstream Service Flow, the default value of this object is bestEffort(2). For QOS parameter sets of downstream Service Flows, this object's value is reported as undefined(1).")
_DocsIetfQosParamSetNomPollInterval_Type = Unsigned32
_DocsIetfQosParamSetNomPollInterval_Object = MibTableColumn
docsIetfQosParamSetNomPollInterval = _DocsIetfQosParamSetNomPollInterval_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 11),
    _DocsIetfQosParamSetNomPollInterval_Type()
)
docsIetfQosParamSetNomPollInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetNomPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetNomPollInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosParamSetNomPollInterval.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.4")
if mibBuilder.loadTexts:
    docsIetfQosParamSetNomPollInterval.setDescription("Specifies the nominal interval in microseconds between successive unicast request opportunities on an upstream Service Flow. This object applies only to upstream Service Flows with DocsIetfQosSchedulingType of value nonRealTimePollingService(3), realTimePollingService(4), and unsolictedGrantServiceWithAD(5). The parameter is mandatory for realTimePollingService(4). If the parameter is omitted with nonRealTimePollingService(3), the CMTS uses an implementation-dependent value. If the parameter is omitted with unsolictedGrantServiceWithAD(5), the CMTS uses as a default value the value of the Nominal Grant Interval parameter. In all cases, the CMTS reports the value it is using when the parameter is applicable. The CM reports the signaled parameter value if it was signaled, and 0 otherwise. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0.")
_DocsIetfQosParamSetTolPollJitter_Type = Unsigned32
_DocsIetfQosParamSetTolPollJitter_Object = MibTableColumn
docsIetfQosParamSetTolPollJitter = _DocsIetfQosParamSetTolPollJitter_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 12),
    _DocsIetfQosParamSetTolPollJitter_Type()
)
docsIetfQosParamSetTolPollJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTolPollJitter.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTolPollJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTolPollJitter.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.5")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTolPollJitter.setDescription("Specifies the maximum amount of time in microseconds that the unicast request interval may be delayed from the nominal periodic schedule on an upstream Service Flow. This parameter is applicable only to upstream Service Flows with a DocsIetfQosSchedulingType of realTimePollingService(4) or unsolictedGrantServiceWithAD(5). If the referenced parameter is applicable but not present in the corresponding DOCSIS QOS Parameter Set, the CMTS uses an implementation-dependent value and reports the value it is using. The CM reports a value of 0 in this case. If the parameter is not applicable to the direction or upstream scheduling type of the Service Flow, both CMTS and CM report this object's value as 0.")


class _DocsIetfQosParamSetUnsolicitGrantSize_Type(Integer32):
    """Custom type docsIetfQosParamSetUnsolicitGrantSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosParamSetUnsolicitGrantSize_Type.__name__ = "Integer32"
_DocsIetfQosParamSetUnsolicitGrantSize_Object = MibTableColumn
docsIetfQosParamSetUnsolicitGrantSize = _DocsIetfQosParamSetUnsolicitGrantSize_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 13),
    _DocsIetfQosParamSetUnsolicitGrantSize_Type()
)
docsIetfQosParamSetUnsolicitGrantSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetUnsolicitGrantSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetUnsolicitGrantSize.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.6")
if mibBuilder.loadTexts:
    docsIetfQosParamSetUnsolicitGrantSize.setDescription("Specifies the unsolicited grant size in bytes. The grant size includes the entire MAC frame data PDU from the Frame Control byte to the end of the MAC frame. The referenced parameter is applicable only for upstream flows with a DocsIetfQosSchedulingType of unsolicitedGrantServicewithAD(5) or unsolicitedGrantService(6), and it is mandatory when applicable. Both CMTS and CM report the signaled value of the parameter in this case. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0.")
_DocsIetfQosParamSetNomGrantInterval_Type = Unsigned32
_DocsIetfQosParamSetNomGrantInterval_Object = MibTableColumn
docsIetfQosParamSetNomGrantInterval = _DocsIetfQosParamSetNomGrantInterval_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 14),
    _DocsIetfQosParamSetNomGrantInterval_Type()
)
docsIetfQosParamSetNomGrantInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetNomGrantInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetNomGrantInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosParamSetNomGrantInterval.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.7")
if mibBuilder.loadTexts:
    docsIetfQosParamSetNomGrantInterval.setDescription("Specifies the nominal interval in microseconds between successive data grant opportunities on an upstream Service Flow. The referenced parameter is applicable only for upstream flows with a DocsIetfQosSchedulingType of unsolicitedGrantServicewithAD(5) or unsolicitedGrantService(6), and it is mandatory when applicable. Both CMTS and CM report the signaled value of the parameter in this case. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0.")
_DocsIetfQosParamSetTolGrantJitter_Type = Unsigned32
_DocsIetfQosParamSetTolGrantJitter_Object = MibTableColumn
docsIetfQosParamSetTolGrantJitter = _DocsIetfQosParamSetTolGrantJitter_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 15),
    _DocsIetfQosParamSetTolGrantJitter_Type()
)
docsIetfQosParamSetTolGrantJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTolGrantJitter.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTolGrantJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTolGrantJitter.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.8")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTolGrantJitter.setDescription("Specifies the maximum amount of time in microseconds that the transmission opportunities may be delayed from the nominal periodic schedule. The referenced parameter is applicable only for upstream flows with a DocsIetfQosSchedulingType of unsolicitedGrantServicewithAD(5) or unsolicitedGrantService(6), and it is mandatory when applicable. Both CMTS and CM report the signaled value of the parameter in this case. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0.")


class _DocsIetfQosParamSetGrantsPerInterval_Type(Integer32):
    """Custom type docsIetfQosParamSetGrantsPerInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )


_DocsIetfQosParamSetGrantsPerInterval_Type.__name__ = "Integer32"
_DocsIetfQosParamSetGrantsPerInterval_Object = MibTableColumn
docsIetfQosParamSetGrantsPerInterval = _DocsIetfQosParamSetGrantsPerInterval_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 16),
    _DocsIetfQosParamSetGrantsPerInterval_Type()
)
docsIetfQosParamSetGrantsPerInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetGrantsPerInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetGrantsPerInterval.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.9")
if mibBuilder.loadTexts:
    docsIetfQosParamSetGrantsPerInterval.setDescription("Specifies the number of data grants per Nominal Grant Interval (docsIetfQosParamSetNomGrantInterval). The referenced parameter is applicable only for upstream flows with a DocsIetfQosSchedulingType of unsolicitedGrantServicewithAD(5) or unsolicitedGrantService(6), and it is mandatory when applicable. Both CMTS and CM report the signaled value of the parameter in this case. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0.")


class _DocsIetfQosParamSetTosAndMask_Type(OctetString):
    """Custom type docsIetfQosParamSetTosAndMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsIetfQosParamSetTosAndMask_Type.__name__ = "OctetString"
_DocsIetfQosParamSetTosAndMask_Object = MibTableColumn
docsIetfQosParamSetTosAndMask = _DocsIetfQosParamSetTosAndMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 17),
    _DocsIetfQosParamSetTosAndMask_Type()
)
docsIetfQosParamSetTosAndMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTosAndMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTosAndMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.10; RFC 3168, The Addition of Explicit Congestion Notification (ECN) to IP; RFC 3260, New Terminology and Clarifications for Diffserv.")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTosAndMask.setDescription("Specifies the AND mask for the IP TOS byte for overwriting IP packet's TOS value. The IP packet TOS byte is bitwise ANDed with docsIetfQosParamSetTosAndMask, and the result is bitwise ORed with docsIetfQosParamSetTosORMask and the result is written to the IP packet TOS byte. A value of 'FF'H for docsIetfQosParamSetTosAndMask and a value of '00'H for docsIetfQosParamSetTosOrMask means that the IP Packet TOS byte is not overwritten. This combination is reported if the referenced parameter is not present in a QOS Parameter Set. The IP TOS octet as originally defined in RFC 791 has been superseded by the 6-bit Differentiated Services Field (DSField, RFC 3260) and the 2-bit Explicit Congestion Notification Field (ECN field, RFC 3168). Network operators SHOULD avoid specifying values of docsIetfQosParamSetTosAndMask and docsIetfQosParamSetTosORMask that would result in the modification of the ECN bits. In particular, operators should not use values of docsIetfQosParamSetTosAndMask that have either of the least-significant two bits set to 0. Similarly, operators should not use values of docsIetfQosParamSetTosORMask that have either of the least-significant two bits set to 1. Even though this object is only enforced by the Cable Modem Termination System (CMTS), Cable Modems MUST report the value as signaled in the referenced parameter.")


class _DocsIetfQosParamSetTosOrMask_Type(OctetString):
    """Custom type docsIetfQosParamSetTosOrMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsIetfQosParamSetTosOrMask_Type.__name__ = "OctetString"
_DocsIetfQosParamSetTosOrMask_Object = MibTableColumn
docsIetfQosParamSetTosOrMask = _DocsIetfQosParamSetTosOrMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 18),
    _DocsIetfQosParamSetTosOrMask_Type()
)
docsIetfQosParamSetTosOrMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTosOrMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTosOrMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.10; RFC 3168, The Addition of Explicit Congestion Notification (ECN) to IP; RFC 3260, New Terminology and Clarifications for Diffserv.")
if mibBuilder.loadTexts:
    docsIetfQosParamSetTosOrMask.setDescription("Specifies the OR mask for the IP TOS byte. See the description of docsIetfQosParamSetTosAndMask for further details. The IP TOS octet as originally defined in RFC 791 has been superseded by the 6-bit Differentiated Services Field (DSField, RFC 3260) and the 2-bit Explicit Congestion Notification Field (ECN field, RFC 3168). Network operators SHOULD avoid specifying values of docsIetfQosParamSetTosAndMask and docsIetfQosParamSetTosORMask that would result in the modification of the ECN bits.")
_DocsIetfQosParamSetMaxLatency_Type = Unsigned32
_DocsIetfQosParamSetMaxLatency_Object = MibTableColumn
docsIetfQosParamSetMaxLatency = _DocsIetfQosParamSetMaxLatency_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 19),
    _DocsIetfQosParamSetMaxLatency_Type()
)
docsIetfQosParamSetMaxLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxLatency.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxLatency.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxLatency.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.7.1")
if mibBuilder.loadTexts:
    docsIetfQosParamSetMaxLatency.setDescription("Specifies the maximum latency between the reception of a packet by the CMTS on its NSI and the forwarding of the packet to the RF interface. A value of 0 signifies no maximum latency is enforced. This object only applies to downstream Service Flows. If the referenced parameter is not present in the corresponding downstream DOCSIS QOS Parameter Set, the default value is 0. This parameter is not applicable to upstream DOCSIS QOS Parameter Sets, and its value is reported as 0 in this case.")


class _DocsIetfQosParamSetType_Type(Integer32):
    """Custom type docsIetfQosParamSetType based on Integer32"""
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
          ("admitted", 2),
          ("provisioned", 3))
    )


_DocsIetfQosParamSetType_Type.__name__ = "Integer32"
_DocsIetfQosParamSetType_Object = MibTableColumn
docsIetfQosParamSetType = _DocsIetfQosParamSetType_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 20),
    _DocsIetfQosParamSetType_Type()
)
docsIetfQosParamSetType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosParamSetType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetType.setReference("SP-RFIv2.0-I06-040804, 8.1.5")
if mibBuilder.loadTexts:
    docsIetfQosParamSetType.setDescription("Defines the type of the QOS parameter set defined by this row. active(1) indicates the Active QOS parameter set, describing the service currently being provided by the DOCSIS MAC domain to the Service Flow. admitted(2) indicates the Admitted QOS Parameter Set, describing services reserved by the DOCSIS MAC domain for use by the service flow. provisioned (3) describes the QOS Parameter Set defined in the DOCSIS CM Configuration file for the Service Flow.")


class _DocsIetfQosParamSetRequestPolicyOct_Type(OctetString):
    """Custom type docsIetfQosParamSetRequestPolicyOct based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_DocsIetfQosParamSetRequestPolicyOct_Type.__name__ = "OctetString"
_DocsIetfQosParamSetRequestPolicyOct_Object = MibTableColumn
docsIetfQosParamSetRequestPolicyOct = _DocsIetfQosParamSetRequestPolicyOct_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 21),
    _DocsIetfQosParamSetRequestPolicyOct_Type()
)
docsIetfQosParamSetRequestPolicyOct.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetRequestPolicyOct.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetRequestPolicyOct.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.3")
if mibBuilder.loadTexts:
    docsIetfQosParamSetRequestPolicyOct.setDescription("Specifies which transmit interval opportunities the CM omits for upstream transmission requests and packet transmissions. This object takes its default value for downstream Service Flows. Unless otherwise indicated, a bit value of 1 means that a CM must not use that opportunity for upstream transmission. If bit 0 is the least significant bit of the least significant (4th) octet, and if bit number is increased with significance, the bit definitions are defined as follows: broadcastReqOpp(0): all CMs broadcast request opportunities priorityReqMulticastReq(1): priority request multicast request opportunities reqDataForReq(2): request/data opportunities for requests reqDataForData(3): request/data opportunities for data piggybackReqWithData(4): piggyback requests with data concatenateData(5): concatenate data fragmentData(6): fragment data suppresspayloadheaders(7): suppress payload headers dropPktsExceedUGSize(8): A value of 1 means that the Service Flow must drop packets that do not fit in the Unsolicited Grant size. If the referenced parameter is not present in a QOS Parameter Set, the value of this object is reported as '00000000'H.")


class _DocsIetfQosParamSetBitMap_Type(Bits):
    """Custom type docsIetfQosParamSetBitMap based on Bits"""
    namedValues = NamedValues(
        *(("trafficPriority", 0),
          ("maxTrafficRate", 1),
          ("maxTrafficBurst", 2),
          ("minReservedRate", 3),
          ("minReservedPkt", 4),
          ("activeTimeout", 5),
          ("admittedTimeout", 6),
          ("maxConcatBurst", 7),
          ("schedulingType", 8),
          ("requestPolicy", 9),
          ("nomPollInterval", 10),
          ("tolPollJitter", 11),
          ("unsolicitGrantSize", 12),
          ("nomGrantInterval", 13),
          ("tolGrantJitter", 14),
          ("grantsPerInterval", 15),
          ("tosOverwrite", 16),
          ("maxLatency", 17))
    )

_DocsIetfQosParamSetBitMap_Type.__name__ = "Bits"
_DocsIetfQosParamSetBitMap_Object = MibTableColumn
docsIetfQosParamSetBitMap = _DocsIetfQosParamSetBitMap_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 2, 1, 22),
    _DocsIetfQosParamSetBitMap_Type()
)
docsIetfQosParamSetBitMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosParamSetBitMap.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetBitMap.setDescription("This object indicates the set of QOS Parameter Set parameters actually signaled in the DOCSIS registration or dynamic service request message that created or modified the QOS Parameter Set. A bit is set to 1 when the parameter described by the indicated reference section is present in the original request. Note that when Service Class names are expanded, the registration or dynamic response message may contain parameters as expanded by the CMTS based on a stored service class. These expanded parameters are not indicated by a 1 bit in this object. Note that even though some QOS Parameter Set parameters may not be signaled in a message (so that the paramater's bit in this object is 0), the DOCSIS specification requires that default values be used. These default values are reported as the corresponding object's value in the row. Note that BITS objects are encoded most significant bit first. For example, if bits 1 and 16 are set, the value of this object is the octet string '400080'H.")
_DocsIetfQosServiceFlowTable_Object = MibTable
docsIetfQosServiceFlowTable = _DocsIetfQosServiceFlowTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 3)
)
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowTable.setDescription("This table describes the set of DOCSIS-QOS Service Flows in a managed device.")
_DocsIetfQosServiceFlowEntry_Object = MibTableRow
docsIetfQosServiceFlowEntry = _DocsIetfQosServiceFlowEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 3, 1)
)
docsIetfQosServiceFlowEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowId"),
)
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowEntry.setDescription("Describes a Service Flow. An entry in the table exists for each Service Flow ID. The ifIndex is an ifType of docsCableMaclayer(127).")


class _DocsIetfQosServiceFlowId_Type(Unsigned32):
    """Custom type docsIetfQosServiceFlowId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIetfQosServiceFlowId_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceFlowId_Object = MibTableColumn
docsIetfQosServiceFlowId = _DocsIetfQosServiceFlowId_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 3, 1, 1),
    _DocsIetfQosServiceFlowId_Type()
)
docsIetfQosServiceFlowId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowId.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.3.2")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowId.setDescription("An index assigned to a Service Flow by CMTS.")


class _DocsIetfQosServiceFlowSID_Type(Unsigned32):
    """Custom type docsIetfQosServiceFlowSID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_DocsIetfQosServiceFlowSID_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceFlowSID_Object = MibTableColumn
docsIetfQosServiceFlowSID = _DocsIetfQosServiceFlowSID_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 3, 1, 2),
    _DocsIetfQosServiceFlowSID_Type()
)
docsIetfQosServiceFlowSID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowSID.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowSID.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.3.3")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowSID.setDescription("Service Identifier (SID) assigned to an admitted or active Service Flow. This object reports a value of 0 if a Service ID is not associated with the Service Flow. Only active or admitted upstream Service Flows will have a Service ID (SID).")
_DocsIetfQosServiceFlowDirection_Type = DocsIetfQosRfMacIfDirection
_DocsIetfQosServiceFlowDirection_Object = MibTableColumn
docsIetfQosServiceFlowDirection = _DocsIetfQosServiceFlowDirection_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 3, 1, 3),
    _DocsIetfQosServiceFlowDirection_Type()
)
docsIetfQosServiceFlowDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowDirection.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.1/2")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowDirection.setDescription("The direction of the Service Flow.")
_DocsIetfQosServiceFlowPrimary_Type = TruthValue
_DocsIetfQosServiceFlowPrimary_Object = MibTableColumn
docsIetfQosServiceFlowPrimary = _DocsIetfQosServiceFlowPrimary_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 3, 1, 4),
    _DocsIetfQosServiceFlowPrimary_Type()
)
docsIetfQosServiceFlowPrimary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPrimary.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPrimary.setReference("SP-RFIv2.0-I06-040804, Section 8.1 ")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPrimary.setDescription("Object reflects whether Service Flow is the primary or a secondary Service Flow. A primary Service Flow is the default Service Flow for otherwise unclassified traffic and all MAC messages.")
_DocsIetfQosServiceFlowStatsTable_Object = MibTable
docsIetfQosServiceFlowStatsTable = _DocsIetfQosServiceFlowStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4)
)
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowStatsTable.setDescription("This table describes statistics associated with the Service Flows in a managed device.")
_DocsIetfQosServiceFlowStatsEntry_Object = MibTableRow
docsIetfQosServiceFlowStatsEntry = _DocsIetfQosServiceFlowStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4, 1)
)
docsIetfQosServiceFlowStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowId"),
)
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowStatsEntry.setDescription("Describes a set of Service Flow statistics. An entry in the table exists for each Service Flow ID. The ifIndex is an ifType of docsCableMaclayer(127).")
_DocsIetfQosServiceFlowPkts_Type = Counter64
_DocsIetfQosServiceFlowPkts_Object = MibTableColumn
docsIetfQosServiceFlowPkts = _DocsIetfQosServiceFlowPkts_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4, 1, 1),
    _DocsIetfQosServiceFlowPkts_Type()
)
docsIetfQosServiceFlowPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPkts.setDescription("For outgoing Service Flows, this object counts the number of Packet Data PDUs forwarded to this Service Flow. For incoming upstream CMTS service flows, this object counts the number of Packet Data PDUs actually received on the Service Flow identified by the SID for which the packet was scheduled. CMs not classifying downstream packets may report this object's value as 0 for downstream Service Flows. This object does not count MAC-specific management messages. Particularly for UGS flows, packets sent on the primary Service Flow in violation of the UGS grant size should be counted only by the instance of this object that is associated with the primary service flow. Unclassified upstream user data packets (i.e., non- MAC-management) forwarded to the primary upstream Service Flow should be counted by the instance of this object that is associated with the primary service flow. This object does include packets counted by docsIetfQosServiceFlowPolicedDelayPkts, but does not include packets counted by docsIetfQosServiceFlowPolicedDropPkts and docsIetfQosServiceFlowPHSUnknowns. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosServiceFlowOctets_Type = Counter64
_DocsIetfQosServiceFlowOctets_Object = MibTableColumn
docsIetfQosServiceFlowOctets = _DocsIetfQosServiceFlowOctets_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4, 1, 2),
    _DocsIetfQosServiceFlowOctets_Type()
)
docsIetfQosServiceFlowOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowOctets.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowOctets.setDescription("The number of octets from the byte after the MAC header HCS to the end of the CRC for all packets counted in the docsIetfQosServiceFlowPkts object for this row. Note that this counts the octets after payload header suppression and before payload header expansion have been applied. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosServiceFlowTimeCreated_Type = TimeStamp
_DocsIetfQosServiceFlowTimeCreated_Object = MibTableColumn
docsIetfQosServiceFlowTimeCreated = _DocsIetfQosServiceFlowTimeCreated_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4, 1, 3),
    _DocsIetfQosServiceFlowTimeCreated_Type()
)
docsIetfQosServiceFlowTimeCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowTimeCreated.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowTimeCreated.setDescription("The value of sysUpTime when the service flow was created.")
_DocsIetfQosServiceFlowTimeActive_Type = Counter32
_DocsIetfQosServiceFlowTimeActive_Object = MibTableColumn
docsIetfQosServiceFlowTimeActive = _DocsIetfQosServiceFlowTimeActive_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4, 1, 4),
    _DocsIetfQosServiceFlowTimeActive_Type()
)
docsIetfQosServiceFlowTimeActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowTimeActive.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowTimeActive.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowTimeActive.setDescription("The number of seconds that the service flow has been active. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosServiceFlowPHSUnknowns_Type = Counter32
_DocsIetfQosServiceFlowPHSUnknowns_Object = MibTableColumn
docsIetfQosServiceFlowPHSUnknowns = _DocsIetfQosServiceFlowPHSUnknowns_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4, 1, 5),
    _DocsIetfQosServiceFlowPHSUnknowns_Type()
)
docsIetfQosServiceFlowPHSUnknowns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPHSUnknowns.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPHSUnknowns.setDescription("For incoming upstream CMTS service flows, this object counts the number of packets received with an unknown payload header suppression index. The service flow is identified by the SID for which the packet was scheduled. On a CM, only this object's instance for the primary downstream service flow counts packets received with an unknown payload header suppression index. All other downstream service flows on CM report this objects value as 0. All outgoing service flows report this object's value as 0. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosServiceFlowPolicedDropPkts_Type = Counter32
_DocsIetfQosServiceFlowPolicedDropPkts_Object = MibTableColumn
docsIetfQosServiceFlowPolicedDropPkts = _DocsIetfQosServiceFlowPolicedDropPkts_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4, 1, 6),
    _DocsIetfQosServiceFlowPolicedDropPkts_Type()
)
docsIetfQosServiceFlowPolicedDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPolicedDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPolicedDropPkts.setDescription("For outgoing service flows, this object counts the number of Packet Data PDUs classified to this service flow dropped due to: (1) implementation-dependent excessive delay while enforcing the Maximum Sustained Traffic Rate; or (2) UGS packets dropped due to exceeding the Unsolicited Grant Size with a Request/Transmission policy that requires such packets to be dropped. Classified packets dropped due to other reasons must be counted in ifOutDiscards for the interface of this service flow. This object reports 0 for incoming service flows. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosServiceFlowPolicedDelayPkts_Type = Counter32
_DocsIetfQosServiceFlowPolicedDelayPkts_Object = MibTableColumn
docsIetfQosServiceFlowPolicedDelayPkts = _DocsIetfQosServiceFlowPolicedDelayPkts_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 4, 1, 7),
    _DocsIetfQosServiceFlowPolicedDelayPkts_Type()
)
docsIetfQosServiceFlowPolicedDelayPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPolicedDelayPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowPolicedDelayPkts.setDescription("This object counts only outgoing packets delayed in order to maintain the Maximum Sustained Traffic Rate. This object will always report a value of 0 for UGS flows because the Maximum Sustained Traffic Rate does not apply. This object is 0 for incoming service flows. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosUpstreamStatsTable_Object = MibTable
docsIetfQosUpstreamStatsTable = _DocsIetfQosUpstreamStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 5)
)
if mibBuilder.loadTexts:
    docsIetfQosUpstreamStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosUpstreamStatsTable.setDescription("This table describes statistics associated with upstream service flows. All counted frames must be received without a Frame Check Sequence (FCS) error.")
_DocsIetfQosUpstreamStatsEntry_Object = MibTableRow
docsIetfQosUpstreamStatsEntry = _DocsIetfQosUpstreamStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 5, 1)
)
docsIetfQosUpstreamStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosSID"),
)
if mibBuilder.loadTexts:
    docsIetfQosUpstreamStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosUpstreamStatsEntry.setDescription("Describes a set of upstream service flow statistics. An entry in the table exists for each upstream Service Flow in a managed device. The ifIndex is an ifType of docsCableMaclayer(127).")


class _DocsIetfQosSID_Type(Unsigned32):
    """Custom type docsIetfQosSID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_DocsIetfQosSID_Type.__name__ = "Unsigned32"
_DocsIetfQosSID_Object = MibTableColumn
docsIetfQosSID = _DocsIetfQosSID_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 5, 1, 1),
    _DocsIetfQosSID_Type()
)
docsIetfQosSID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosSID.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosSID.setDescription("Identifies a service ID for an admitted or active upstream service flow.")
_DocsIetfQosUpstreamFragments_Type = Counter32
_DocsIetfQosUpstreamFragments_Object = MibTableColumn
docsIetfQosUpstreamFragments = _DocsIetfQosUpstreamFragments_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 5, 1, 2),
    _DocsIetfQosUpstreamFragments_Type()
)
docsIetfQosUpstreamFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosUpstreamFragments.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosUpstreamFragments.setDescription("The number of fragmentation headers received on an upstream service flow, regardless of whether the fragment was correctly reassembled into a valid packet. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosUpstreamFragDiscards_Type = Counter32
_DocsIetfQosUpstreamFragDiscards_Object = MibTableColumn
docsIetfQosUpstreamFragDiscards = _DocsIetfQosUpstreamFragDiscards_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 5, 1, 3),
    _DocsIetfQosUpstreamFragDiscards_Type()
)
docsIetfQosUpstreamFragDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosUpstreamFragDiscards.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosUpstreamFragDiscards.setDescription("The number of upstream fragments discarded and not assembled into a valid upstream packet. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosUpstreamConcatBursts_Type = Counter32
_DocsIetfQosUpstreamConcatBursts_Object = MibTableColumn
docsIetfQosUpstreamConcatBursts = _DocsIetfQosUpstreamConcatBursts_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 5, 1, 4),
    _DocsIetfQosUpstreamConcatBursts_Type()
)
docsIetfQosUpstreamConcatBursts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosUpstreamConcatBursts.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosUpstreamConcatBursts.setDescription("The number of concatenation headers received on an upstream service flow. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDynamicServiceStatsTable_Object = MibTable
docsIetfQosDynamicServiceStatsTable = _DocsIetfQosDynamicServiceStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6)
)
if mibBuilder.loadTexts:
    docsIetfQosDynamicServiceStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDynamicServiceStatsTable.setDescription("This table describes statistics associated with the Dynamic Service Flows in a managed device.")
_DocsIetfQosDynamicServiceStatsEntry_Object = MibTableRow
docsIetfQosDynamicServiceStatsEntry = _DocsIetfQosDynamicServiceStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1)
)
docsIetfQosDynamicServiceStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosIfDirection"),
)
if mibBuilder.loadTexts:
    docsIetfQosDynamicServiceStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDynamicServiceStatsEntry.setDescription("Describes a set of dynamic service flow statistics. Two entries exist for each DOCSIS MAC layer interface for the upstream and downstream direction. On the CMTS, the downstream direction row indicates messages transmitted or transactions originated by the CMTS. The upstream direction row indicates messages received or transaction originated by the CM. On the CM, the downstream direction row indicates messages received or transactions originated by the CMTS. The upstream direction row indicates messages transmitted by the CM or transactions originated by the CM. The ifIndex is an ifType of docsCableMaclayer(127).")
_DocsIetfQosIfDirection_Type = DocsIetfQosRfMacIfDirection
_DocsIetfQosIfDirection_Object = MibTableColumn
docsIetfQosIfDirection = _DocsIetfQosIfDirection_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 1),
    _DocsIetfQosIfDirection_Type()
)
docsIetfQosIfDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosIfDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosIfDirection.setDescription("The direction of interface.")
_DocsIetfQosDSAReqs_Type = Counter32
_DocsIetfQosDSAReqs_Object = MibTableColumn
docsIetfQosDSAReqs = _DocsIetfQosDSAReqs_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 2),
    _DocsIetfQosDSAReqs_Type()
)
docsIetfQosDSAReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDSAReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDSAReqs.setDescription("The number of Dynamic Service Addition Requests, including retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDSARsps_Type = Counter32
_DocsIetfQosDSARsps_Object = MibTableColumn
docsIetfQosDSARsps = _DocsIetfQosDSARsps_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 3),
    _DocsIetfQosDSARsps_Type()
)
docsIetfQosDSARsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDSARsps.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDSARsps.setDescription("The number of Dynamic Service Addition Responses, including retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDSAAcks_Type = Counter32
_DocsIetfQosDSAAcks_Object = MibTableColumn
docsIetfQosDSAAcks = _DocsIetfQosDSAAcks_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 4),
    _DocsIetfQosDSAAcks_Type()
)
docsIetfQosDSAAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDSAAcks.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDSAAcks.setDescription("The number of Dynamic Service Addition Acknowledgements, including retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDSCReqs_Type = Counter32
_DocsIetfQosDSCReqs_Object = MibTableColumn
docsIetfQosDSCReqs = _DocsIetfQosDSCReqs_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 5),
    _DocsIetfQosDSCReqs_Type()
)
docsIetfQosDSCReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDSCReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDSCReqs.setDescription("The number of Dynamic Service Change Requests, including retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDSCRsps_Type = Counter32
_DocsIetfQosDSCRsps_Object = MibTableColumn
docsIetfQosDSCRsps = _DocsIetfQosDSCRsps_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 6),
    _DocsIetfQosDSCRsps_Type()
)
docsIetfQosDSCRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDSCRsps.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDSCRsps.setDescription("The number of Dynamic Service Change Responses, including retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDSCAcks_Type = Counter32
_DocsIetfQosDSCAcks_Object = MibTableColumn
docsIetfQosDSCAcks = _DocsIetfQosDSCAcks_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 7),
    _DocsIetfQosDSCAcks_Type()
)
docsIetfQosDSCAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDSCAcks.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDSCAcks.setDescription("The number of Dynamic Service Change Acknowledgements, including retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDSDReqs_Type = Counter32
_DocsIetfQosDSDReqs_Object = MibTableColumn
docsIetfQosDSDReqs = _DocsIetfQosDSDReqs_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 8),
    _DocsIetfQosDSDReqs_Type()
)
docsIetfQosDSDReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDSDReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDSDReqs.setDescription("The number of Dynamic Service Delete Requests, including retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDSDRsps_Type = Counter32
_DocsIetfQosDSDRsps_Object = MibTableColumn
docsIetfQosDSDRsps = _DocsIetfQosDSDRsps_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 9),
    _DocsIetfQosDSDRsps_Type()
)
docsIetfQosDSDRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDSDRsps.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDSDRsps.setDescription("The number of Dynamic Service Delete Responses, including retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDynamicAdds_Type = Counter32
_DocsIetfQosDynamicAdds_Object = MibTableColumn
docsIetfQosDynamicAdds = _DocsIetfQosDynamicAdds_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 10),
    _DocsIetfQosDynamicAdds_Type()
)
docsIetfQosDynamicAdds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDynamicAdds.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDynamicAdds.setDescription("The number of successful Dynamic Service Addition transactions. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDynamicAddFails_Type = Counter32
_DocsIetfQosDynamicAddFails_Object = MibTableColumn
docsIetfQosDynamicAddFails = _DocsIetfQosDynamicAddFails_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 11),
    _DocsIetfQosDynamicAddFails_Type()
)
docsIetfQosDynamicAddFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDynamicAddFails.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDynamicAddFails.setDescription("The number of failed Dynamic Service Addition transactions. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDynamicChanges_Type = Counter32
_DocsIetfQosDynamicChanges_Object = MibTableColumn
docsIetfQosDynamicChanges = _DocsIetfQosDynamicChanges_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 12),
    _DocsIetfQosDynamicChanges_Type()
)
docsIetfQosDynamicChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDynamicChanges.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDynamicChanges.setDescription("The number of successful Dynamic Service Change transactions. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDynamicChangeFails_Type = Counter32
_DocsIetfQosDynamicChangeFails_Object = MibTableColumn
docsIetfQosDynamicChangeFails = _DocsIetfQosDynamicChangeFails_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 13),
    _DocsIetfQosDynamicChangeFails_Type()
)
docsIetfQosDynamicChangeFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDynamicChangeFails.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDynamicChangeFails.setDescription("The number of failed Dynamic Service Change transactions. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDynamicDeletes_Type = Counter32
_DocsIetfQosDynamicDeletes_Object = MibTableColumn
docsIetfQosDynamicDeletes = _DocsIetfQosDynamicDeletes_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 14),
    _DocsIetfQosDynamicDeletes_Type()
)
docsIetfQosDynamicDeletes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDynamicDeletes.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDynamicDeletes.setDescription("The number of successful Dynamic Service Delete transactions. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDynamicDeleteFails_Type = Counter32
_DocsIetfQosDynamicDeleteFails_Object = MibTableColumn
docsIetfQosDynamicDeleteFails = _DocsIetfQosDynamicDeleteFails_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 15),
    _DocsIetfQosDynamicDeleteFails_Type()
)
docsIetfQosDynamicDeleteFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDynamicDeleteFails.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDynamicDeleteFails.setDescription("The number of failed Dynamic Service Delete transactions. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDCCReqs_Type = Counter32
_DocsIetfQosDCCReqs_Object = MibTableColumn
docsIetfQosDCCReqs = _DocsIetfQosDCCReqs_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 16),
    _DocsIetfQosDCCReqs_Type()
)
docsIetfQosDCCReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDCCReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDCCReqs.setDescription("The number of Dynamic Channel Change Request messages traversing an interface. This count is nonzero only on downstream direction rows. This count should include the number of retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDCCRsps_Type = Counter32
_DocsIetfQosDCCRsps_Object = MibTableColumn
docsIetfQosDCCRsps = _DocsIetfQosDCCRsps_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 17),
    _DocsIetfQosDCCRsps_Type()
)
docsIetfQosDCCRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDCCRsps.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDCCRsps.setDescription("The number of Dynamic Channel Change Response messages traversing an interface. This count is nonzero only on upstream direction rows. This count should include the number of retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDCCAcks_Type = Counter32
_DocsIetfQosDCCAcks_Object = MibTableColumn
docsIetfQosDCCAcks = _DocsIetfQosDCCAcks_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 18),
    _DocsIetfQosDCCAcks_Type()
)
docsIetfQosDCCAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDCCAcks.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDCCAcks.setDescription("The number of Dynamic Channel Change Acknowledgement messages traversing an interface. This count is nonzero only on downstream direction rows. This count should include the number of retries. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDCCs_Type = Counter32
_DocsIetfQosDCCs_Object = MibTableColumn
docsIetfQosDCCs = _DocsIetfQosDCCs_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 19),
    _DocsIetfQosDCCs_Type()
)
docsIetfQosDCCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDCCs.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDCCs.setDescription("The number of successful Dynamic Channel Change transactions. This count is nonzero only on downstream direction rows. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosDCCFails_Type = Counter32
_DocsIetfQosDCCFails_Object = MibTableColumn
docsIetfQosDCCFails = _DocsIetfQosDCCFails_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 6, 1, 20),
    _DocsIetfQosDCCFails_Type()
)
docsIetfQosDCCFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosDCCFails.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosDCCFails.setDescription("The number of failed Dynamic Channel Change transactions. This count is nonzero only on downstream direction rows. This counter's last discontinuity is the ifCounterDiscontinuityTime for the same ifIndex that indexes this object.")
_DocsIetfQosServiceFlowLogTable_Object = MibTable
docsIetfQosServiceFlowLogTable = _DocsIetfQosServiceFlowLogTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7)
)
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTable.setDescription("This table contains a log of the disconnected Service Flows in a managed device.")
_DocsIetfQosServiceFlowLogEntry_Object = MibTableRow
docsIetfQosServiceFlowLogEntry = _DocsIetfQosServiceFlowLogEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1)
)
docsIetfQosServiceFlowLogEntry.setIndexNames(
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogIndex"),
)
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogEntry.setDescription("The information regarding a single disconnected service flow.")


class _DocsIetfQosServiceFlowLogIndex_Type(Unsigned32):
    """Custom type docsIetfQosServiceFlowLogIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIetfQosServiceFlowLogIndex_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceFlowLogIndex_Object = MibTableColumn
docsIetfQosServiceFlowLogIndex = _DocsIetfQosServiceFlowLogIndex_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 1),
    _DocsIetfQosServiceFlowLogIndex_Type()
)
docsIetfQosServiceFlowLogIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogIndex.setDescription("Unique index for a logged service flow.")
_DocsIetfQosServiceFlowLogIfIndex_Type = InterfaceIndex
_DocsIetfQosServiceFlowLogIfIndex_Object = MibTableColumn
docsIetfQosServiceFlowLogIfIndex = _DocsIetfQosServiceFlowLogIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 2),
    _DocsIetfQosServiceFlowLogIfIndex_Type()
)
docsIetfQosServiceFlowLogIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogIfIndex.setDescription("The ifIndex of ifType docsCableMaclayer(127) on the CMTS where the service flow was present.")


class _DocsIetfQosServiceFlowLogSFID_Type(Unsigned32):
    """Custom type docsIetfQosServiceFlowLogSFID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIetfQosServiceFlowLogSFID_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceFlowLogSFID_Object = MibTableColumn
docsIetfQosServiceFlowLogSFID = _DocsIetfQosServiceFlowLogSFID_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 3),
    _DocsIetfQosServiceFlowLogSFID_Type()
)
docsIetfQosServiceFlowLogSFID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogSFID.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogSFID.setDescription("The index assigned to the service flow by the CMTS.")
_DocsIetfQosServiceFlowLogCmMac_Type = MacAddress
_DocsIetfQosServiceFlowLogCmMac_Object = MibTableColumn
docsIetfQosServiceFlowLogCmMac = _DocsIetfQosServiceFlowLogCmMac_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 4),
    _DocsIetfQosServiceFlowLogCmMac_Type()
)
docsIetfQosServiceFlowLogCmMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogCmMac.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogCmMac.setDescription("The MAC address for the cable modem associated with the service flow.")
_DocsIetfQosServiceFlowLogPkts_Type = Counter64
_DocsIetfQosServiceFlowLogPkts_Object = MibTableColumn
docsIetfQosServiceFlowLogPkts = _DocsIetfQosServiceFlowLogPkts_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 5),
    _DocsIetfQosServiceFlowLogPkts_Type()
)
docsIetfQosServiceFlowLogPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogPkts.setDescription("The number of packets counted on this service flow after payload header suppression.")
_DocsIetfQosServiceFlowLogOctets_Type = Counter64
_DocsIetfQosServiceFlowLogOctets_Object = MibTableColumn
docsIetfQosServiceFlowLogOctets = _DocsIetfQosServiceFlowLogOctets_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 6),
    _DocsIetfQosServiceFlowLogOctets_Type()
)
docsIetfQosServiceFlowLogOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogOctets.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogOctets.setDescription("The number of octets counted on this service flow after payload header suppression.")
_DocsIetfQosServiceFlowLogTimeDeleted_Type = TimeStamp
_DocsIetfQosServiceFlowLogTimeDeleted_Object = MibTableColumn
docsIetfQosServiceFlowLogTimeDeleted = _DocsIetfQosServiceFlowLogTimeDeleted_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 7),
    _DocsIetfQosServiceFlowLogTimeDeleted_Type()
)
docsIetfQosServiceFlowLogTimeDeleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTimeDeleted.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTimeDeleted.setDescription("The value of sysUpTime when the service flow was deleted.")
_DocsIetfQosServiceFlowLogTimeCreated_Type = TimeStamp
_DocsIetfQosServiceFlowLogTimeCreated_Object = MibTableColumn
docsIetfQosServiceFlowLogTimeCreated = _DocsIetfQosServiceFlowLogTimeCreated_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 8),
    _DocsIetfQosServiceFlowLogTimeCreated_Type()
)
docsIetfQosServiceFlowLogTimeCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTimeCreated.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTimeCreated.setDescription("The value of sysUpTime when the service flow was created.")
_DocsIetfQosServiceFlowLogTimeActive_Type = Counter32
_DocsIetfQosServiceFlowLogTimeActive_Object = MibTableColumn
docsIetfQosServiceFlowLogTimeActive = _DocsIetfQosServiceFlowLogTimeActive_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 9),
    _DocsIetfQosServiceFlowLogTimeActive_Type()
)
docsIetfQosServiceFlowLogTimeActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTimeActive.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTimeActive.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogTimeActive.setDescription("The total time that the service flow was active.")
_DocsIetfQosServiceFlowLogDirection_Type = DocsIetfQosRfMacIfDirection
_DocsIetfQosServiceFlowLogDirection_Object = MibTableColumn
docsIetfQosServiceFlowLogDirection = _DocsIetfQosServiceFlowLogDirection_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 10),
    _DocsIetfQosServiceFlowLogDirection_Type()
)
docsIetfQosServiceFlowLogDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogDirection.setDescription("The value of docsIetfQosServiceFlowDirection for the service flow.")
_DocsIetfQosServiceFlowLogPrimary_Type = TruthValue
_DocsIetfQosServiceFlowLogPrimary_Object = MibTableColumn
docsIetfQosServiceFlowLogPrimary = _DocsIetfQosServiceFlowLogPrimary_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 11),
    _DocsIetfQosServiceFlowLogPrimary_Type()
)
docsIetfQosServiceFlowLogPrimary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogPrimary.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogPrimary.setDescription("The value of docsIetfQosServiceFlowPrimary for the service flow.")
_DocsIetfQosServiceFlowLogServiceClassName_Type = SnmpAdminString
_DocsIetfQosServiceFlowLogServiceClassName_Object = MibTableColumn
docsIetfQosServiceFlowLogServiceClassName = _DocsIetfQosServiceFlowLogServiceClassName_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 12),
    _DocsIetfQosServiceFlowLogServiceClassName_Type()
)
docsIetfQosServiceFlowLogServiceClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogServiceClassName.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogServiceClassName.setDescription("The value of docsIetfQosParamSetServiceClassName for the provisioned QOS Parameter Set of the service flow.")
_DocsIetfQosServiceFlowLogPolicedDropPkts_Type = Counter32
_DocsIetfQosServiceFlowLogPolicedDropPkts_Object = MibTableColumn
docsIetfQosServiceFlowLogPolicedDropPkts = _DocsIetfQosServiceFlowLogPolicedDropPkts_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 13),
    _DocsIetfQosServiceFlowLogPolicedDropPkts_Type()
)
docsIetfQosServiceFlowLogPolicedDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogPolicedDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogPolicedDropPkts.setDescription("The final value of docsIetfQosServiceFlowPolicedDropPkts for the service flow.")
_DocsIetfQosServiceFlowLogPolicedDelayPkts_Type = Counter32
_DocsIetfQosServiceFlowLogPolicedDelayPkts_Object = MibTableColumn
docsIetfQosServiceFlowLogPolicedDelayPkts = _DocsIetfQosServiceFlowLogPolicedDelayPkts_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 14),
    _DocsIetfQosServiceFlowLogPolicedDelayPkts_Type()
)
docsIetfQosServiceFlowLogPolicedDelayPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogPolicedDelayPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogPolicedDelayPkts.setDescription("The final value of docsIetfQosServiceFlowPolicedDelayPkts for the service flow.")


class _DocsIetfQosServiceFlowLogControl_Type(Integer32):
    """Custom type docsIetfQosServiceFlowLogControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              6)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("destroy", 6))
    )


_DocsIetfQosServiceFlowLogControl_Type.__name__ = "Integer32"
_DocsIetfQosServiceFlowLogControl_Object = MibTableColumn
docsIetfQosServiceFlowLogControl = _DocsIetfQosServiceFlowLogControl_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 7, 1, 15),
    _DocsIetfQosServiceFlowLogControl_Type()
)
docsIetfQosServiceFlowLogControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogControl.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceFlowLogControl.setDescription("Setting this object to the value destroy(6) removes this entry from the table. Reading this object returns the value active(1).")
_DocsIetfQosServiceClassTable_Object = MibTable
docsIetfQosServiceClassTable = _DocsIetfQosServiceClassTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8)
)
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTable.setDescription("This table describes the set of DOCSIS-QOS Service Classes in a CMTS.")
_DocsIetfQosServiceClassEntry_Object = MibTableRow
docsIetfQosServiceClassEntry = _DocsIetfQosServiceClassEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1)
)
docsIetfQosServiceClassEntry.setIndexNames(
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassName"),
)
if mibBuilder.loadTexts:
    docsIetfQosServiceClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassEntry.setDescription("A provisioned service class on a CMTS. Each entry defines a template for certain DOCSIS QOS Parameter Set values. When a CM creates or modifies an Admitted QOS Parameter Set for a Service Flow, it may reference a Service Class Name instead of providing explicit QOS Parameter Set values. In this case, the CMTS populates the QOS Parameter Set with the applicable corresponding values from the named Service Class. Subsequent changes to a Service Class row do not affect the QOS Parameter Set values of any service flows already admitted. A service class template applies to only a single direction, as indicated in the docsIetfQosServiceClassDirection object.")


class _DocsIetfQosServiceClassName_Type(SnmpAdminString):
    """Custom type docsIetfQosServiceClassName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_DocsIetfQosServiceClassName_Type.__name__ = "SnmpAdminString"
_DocsIetfQosServiceClassName_Object = MibTableColumn
docsIetfQosServiceClassName = _DocsIetfQosServiceClassName_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 1),
    _DocsIetfQosServiceClassName_Type()
)
docsIetfQosServiceClassName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassName.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassName.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.3.4")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassName.setDescription("Service Class Name. DOCSIS specifies that the maximum size is 16 ASCII characters including a terminating zero. The terminating zero is not represented in this SnmpAdminString syntax object.")
_DocsIetfQosServiceClassStatus_Type = RowStatus
_DocsIetfQosServiceClassStatus_Object = MibTableColumn
docsIetfQosServiceClassStatus = _DocsIetfQosServiceClassStatus_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 2),
    _DocsIetfQosServiceClassStatus_Type()
)
docsIetfQosServiceClassStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassStatus.setDescription("Used to create or delete rows in this table. There is no restriction on the ability to change values in this row while the row is active. Inactive rows need not be timed out.")


class _DocsIetfQosServiceClassPriority_Type(Integer32):
    """Custom type docsIetfQosServiceClassPriority based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsIetfQosServiceClassPriority_Type.__name__ = "Integer32"
_DocsIetfQosServiceClassPriority_Object = MibTableColumn
docsIetfQosServiceClassPriority = _DocsIetfQosServiceClassPriority_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 3),
    _DocsIetfQosServiceClassPriority_Type()
)
docsIetfQosServiceClassPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPriority.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPriority.setDescription("Template for docsIetfQosParamSetPriority.")


class _DocsIetfQosServiceClassMaxTrafficRate_Type(DocsIetfQosBitRate):
    """Custom type docsIetfQosServiceClassMaxTrafficRate based on DocsIetfQosBitRate"""
    defaultValue = 0


_DocsIetfQosServiceClassMaxTrafficRate_Type.__name__ = "DocsIetfQosBitRate"
_DocsIetfQosServiceClassMaxTrafficRate_Object = MibTableColumn
docsIetfQosServiceClassMaxTrafficRate = _DocsIetfQosServiceClassMaxTrafficRate_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 4),
    _DocsIetfQosServiceClassMaxTrafficRate_Type()
)
docsIetfQosServiceClassMaxTrafficRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxTrafficRate.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxTrafficRate.setDescription("Template for docsIetfQosParamSetMaxTrafficRate.")


class _DocsIetfQosServiceClassMaxTrafficBurst_Type(Unsigned32):
    """Custom type docsIetfQosServiceClassMaxTrafficBurst based on Unsigned32"""
    defaultValue = 3044


_DocsIetfQosServiceClassMaxTrafficBurst_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceClassMaxTrafficBurst_Object = MibTableColumn
docsIetfQosServiceClassMaxTrafficBurst = _DocsIetfQosServiceClassMaxTrafficBurst_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 5),
    _DocsIetfQosServiceClassMaxTrafficBurst_Type()
)
docsIetfQosServiceClassMaxTrafficBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxTrafficBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxTrafficBurst.setDescription("Template for docsIetfQosParamSetMaxTrafficBurst.")


class _DocsIetfQosServiceClassMinReservedRate_Type(DocsIetfQosBitRate):
    """Custom type docsIetfQosServiceClassMinReservedRate based on DocsIetfQosBitRate"""
    defaultValue = 0


_DocsIetfQosServiceClassMinReservedRate_Type.__name__ = "DocsIetfQosBitRate"
_DocsIetfQosServiceClassMinReservedRate_Object = MibTableColumn
docsIetfQosServiceClassMinReservedRate = _DocsIetfQosServiceClassMinReservedRate_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 6),
    _DocsIetfQosServiceClassMinReservedRate_Type()
)
docsIetfQosServiceClassMinReservedRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMinReservedRate.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMinReservedRate.setDescription("Template for docsIetfQosParamSEtMinReservedRate.")


class _DocsIetfQosServiceClassMinReservedPkt_Type(Integer32):
    """Custom type docsIetfQosServiceClassMinReservedPkt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosServiceClassMinReservedPkt_Type.__name__ = "Integer32"
_DocsIetfQosServiceClassMinReservedPkt_Object = MibTableColumn
docsIetfQosServiceClassMinReservedPkt = _DocsIetfQosServiceClassMinReservedPkt_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 7),
    _DocsIetfQosServiceClassMinReservedPkt_Type()
)
docsIetfQosServiceClassMinReservedPkt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMinReservedPkt.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMinReservedPkt.setDescription("Template for docsIetfQosParamSetMinReservedPkt.")


class _DocsIetfQosServiceClassMaxConcatBurst_Type(Integer32):
    """Custom type docsIetfQosServiceClassMaxConcatBurst based on Integer32"""
    defaultValue = 1522

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosServiceClassMaxConcatBurst_Type.__name__ = "Integer32"
_DocsIetfQosServiceClassMaxConcatBurst_Object = MibTableColumn
docsIetfQosServiceClassMaxConcatBurst = _DocsIetfQosServiceClassMaxConcatBurst_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 8),
    _DocsIetfQosServiceClassMaxConcatBurst_Type()
)
docsIetfQosServiceClassMaxConcatBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxConcatBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxConcatBurst.setDescription("Template for docsIetfQosParamSetMaxConcatBurst.")


class _DocsIetfQosServiceClassNomPollInterval_Type(Unsigned32):
    """Custom type docsIetfQosServiceClassNomPollInterval based on Unsigned32"""
    defaultValue = 0


_DocsIetfQosServiceClassNomPollInterval_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceClassNomPollInterval_Object = MibTableColumn
docsIetfQosServiceClassNomPollInterval = _DocsIetfQosServiceClassNomPollInterval_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 9),
    _DocsIetfQosServiceClassNomPollInterval_Type()
)
docsIetfQosServiceClassNomPollInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassNomPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassNomPollInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassNomPollInterval.setDescription("Template for docsIetfQosParamSetNomPollInterval.")


class _DocsIetfQosServiceClassTolPollJitter_Type(Unsigned32):
    """Custom type docsIetfQosServiceClassTolPollJitter based on Unsigned32"""
    defaultValue = 0


_DocsIetfQosServiceClassTolPollJitter_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceClassTolPollJitter_Object = MibTableColumn
docsIetfQosServiceClassTolPollJitter = _DocsIetfQosServiceClassTolPollJitter_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 10),
    _DocsIetfQosServiceClassTolPollJitter_Type()
)
docsIetfQosServiceClassTolPollJitter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTolPollJitter.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTolPollJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTolPollJitter.setDescription("Template for docsIetfQosParamSetTolPollJitter.")


class _DocsIetfQosServiceClassUnsolicitGrantSize_Type(Integer32):
    """Custom type docsIetfQosServiceClassUnsolicitGrantSize based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosServiceClassUnsolicitGrantSize_Type.__name__ = "Integer32"
_DocsIetfQosServiceClassUnsolicitGrantSize_Object = MibTableColumn
docsIetfQosServiceClassUnsolicitGrantSize = _DocsIetfQosServiceClassUnsolicitGrantSize_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 11),
    _DocsIetfQosServiceClassUnsolicitGrantSize_Type()
)
docsIetfQosServiceClassUnsolicitGrantSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassUnsolicitGrantSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassUnsolicitGrantSize.setDescription("Template for docsIetfQosParamSetUnsolicitGrantSize.")


class _DocsIetfQosServiceClassNomGrantInterval_Type(Unsigned32):
    """Custom type docsIetfQosServiceClassNomGrantInterval based on Unsigned32"""
    defaultValue = 0


_DocsIetfQosServiceClassNomGrantInterval_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceClassNomGrantInterval_Object = MibTableColumn
docsIetfQosServiceClassNomGrantInterval = _DocsIetfQosServiceClassNomGrantInterval_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 12),
    _DocsIetfQosServiceClassNomGrantInterval_Type()
)
docsIetfQosServiceClassNomGrantInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassNomGrantInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassNomGrantInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassNomGrantInterval.setDescription("Template for docsIetfQosParamSetNomGrantInterval.")


class _DocsIetfQosServiceClassTolGrantJitter_Type(Unsigned32):
    """Custom type docsIetfQosServiceClassTolGrantJitter based on Unsigned32"""
    defaultValue = 0


_DocsIetfQosServiceClassTolGrantJitter_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceClassTolGrantJitter_Object = MibTableColumn
docsIetfQosServiceClassTolGrantJitter = _DocsIetfQosServiceClassTolGrantJitter_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 13),
    _DocsIetfQosServiceClassTolGrantJitter_Type()
)
docsIetfQosServiceClassTolGrantJitter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTolGrantJitter.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTolGrantJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTolGrantJitter.setDescription("Template for docsIetfQosParamSetTolGrantJitter.")


class _DocsIetfQosServiceClassGrantsPerInterval_Type(Integer32):
    """Custom type docsIetfQosServiceClassGrantsPerInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )


_DocsIetfQosServiceClassGrantsPerInterval_Type.__name__ = "Integer32"
_DocsIetfQosServiceClassGrantsPerInterval_Object = MibTableColumn
docsIetfQosServiceClassGrantsPerInterval = _DocsIetfQosServiceClassGrantsPerInterval_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 14),
    _DocsIetfQosServiceClassGrantsPerInterval_Type()
)
docsIetfQosServiceClassGrantsPerInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassGrantsPerInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassGrantsPerInterval.setDescription("Template for docsIetfQosParamSetGrantsPerInterval.")


class _DocsIetfQosServiceClassMaxLatency_Type(Unsigned32):
    """Custom type docsIetfQosServiceClassMaxLatency based on Unsigned32"""
    defaultValue = 0


_DocsIetfQosServiceClassMaxLatency_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceClassMaxLatency_Object = MibTableColumn
docsIetfQosServiceClassMaxLatency = _DocsIetfQosServiceClassMaxLatency_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 15),
    _DocsIetfQosServiceClassMaxLatency_Type()
)
docsIetfQosServiceClassMaxLatency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxLatency.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxLatency.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxLatency.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.7.1")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassMaxLatency.setDescription("Template for docsIetfQosParamSetClassMaxLatency.")


class _DocsIetfQosServiceClassActiveTimeout_Type(Integer32):
    """Custom type docsIetfQosServiceClassActiveTimeout based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosServiceClassActiveTimeout_Type.__name__ = "Integer32"
_DocsIetfQosServiceClassActiveTimeout_Object = MibTableColumn
docsIetfQosServiceClassActiveTimeout = _DocsIetfQosServiceClassActiveTimeout_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 16),
    _DocsIetfQosServiceClassActiveTimeout_Type()
)
docsIetfQosServiceClassActiveTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassActiveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassActiveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassActiveTimeout.setDescription("Template for docsIetfQosParamSetActiveTimeout.")


class _DocsIetfQosServiceClassAdmittedTimeout_Type(Integer32):
    """Custom type docsIetfQosServiceClassAdmittedTimeout based on Integer32"""
    defaultValue = 200

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIetfQosServiceClassAdmittedTimeout_Type.__name__ = "Integer32"
_DocsIetfQosServiceClassAdmittedTimeout_Object = MibTableColumn
docsIetfQosServiceClassAdmittedTimeout = _DocsIetfQosServiceClassAdmittedTimeout_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 17),
    _DocsIetfQosServiceClassAdmittedTimeout_Type()
)
docsIetfQosServiceClassAdmittedTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassAdmittedTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassAdmittedTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassAdmittedTimeout.setDescription("Template for docsIetfQosParamSetAdmittedTimeout.")


class _DocsIetfQosServiceClassSchedulingType_Type(DocsIetfQosSchedulingType):
    """Custom type docsIetfQosServiceClassSchedulingType based on DocsIetfQosSchedulingType"""
    defaultValue = 2


_DocsIetfQosServiceClassSchedulingType_Type.__name__ = "DocsIetfQosSchedulingType"
_DocsIetfQosServiceClassSchedulingType_Object = MibTableColumn
docsIetfQosServiceClassSchedulingType = _DocsIetfQosServiceClassSchedulingType_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 18),
    _DocsIetfQosServiceClassSchedulingType_Type()
)
docsIetfQosServiceClassSchedulingType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassSchedulingType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassSchedulingType.setDescription("Template for docsIetfQosParamSetSchedulingType.")


class _DocsIetfQosServiceClassRequestPolicy_Type(OctetString):
    """Custom type docsIetfQosServiceClassRequestPolicy based on OctetString"""
    defaultHexValue = "00000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_DocsIetfQosServiceClassRequestPolicy_Type.__name__ = "OctetString"
_DocsIetfQosServiceClassRequestPolicy_Object = MibTableColumn
docsIetfQosServiceClassRequestPolicy = _DocsIetfQosServiceClassRequestPolicy_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 19),
    _DocsIetfQosServiceClassRequestPolicy_Type()
)
docsIetfQosServiceClassRequestPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassRequestPolicy.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassRequestPolicy.setDescription("Template for docsIetfQosParamSetRequestPolicyOct.")


class _DocsIetfQosServiceClassTosAndMask_Type(OctetString):
    """Custom type docsIetfQosServiceClassTosAndMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsIetfQosServiceClassTosAndMask_Type.__name__ = "OctetString"
_DocsIetfQosServiceClassTosAndMask_Object = MibTableColumn
docsIetfQosServiceClassTosAndMask = _DocsIetfQosServiceClassTosAndMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 20),
    _DocsIetfQosServiceClassTosAndMask_Type()
)
docsIetfQosServiceClassTosAndMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTosAndMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTosAndMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.10; RFC 3168, The Addition of Explicit Congestion Notification (ECN) to IP; RFC 3260, New Terminology and Clarifications for Diffserv.")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTosAndMask.setDescription("Template for docsIetfQosParamSetTosAndMask. The IP TOS octet as originally defined in RFC 791 has been superseded by the 6-bit Differentiated Services Field (DSField, RFC 3260) and the 2-bit Explicit Congestion Notification Field (ECN field, RFC 3168). Network operators SHOULD avoid specifying values of docsIetfQosServiceClassTosAndMask and docsIetfQosServiceClassTosOrMask that would result in the modification of the ECN bits. In particular, operators should not use values of docsIetfQosServiceClassTosAndMask that have either of the least-significant two bits set to 0. Similarly,operators should not use values of docsIetfQosServiceClassTosOrMask that have either of the least-significant two bits set to 1.")


class _DocsIetfQosServiceClassTosOrMask_Type(OctetString):
    """Custom type docsIetfQosServiceClassTosOrMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsIetfQosServiceClassTosOrMask_Type.__name__ = "OctetString"
_DocsIetfQosServiceClassTosOrMask_Object = MibTableColumn
docsIetfQosServiceClassTosOrMask = _DocsIetfQosServiceClassTosOrMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 21),
    _DocsIetfQosServiceClassTosOrMask_Type()
)
docsIetfQosServiceClassTosOrMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTosOrMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTosOrMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.6.10; RFC 3168, The Addition of Explicit Congestion Notification (ECN) to IP; RFC 3260, New Terminology and Clarifications for Diffserv.")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassTosOrMask.setDescription("Template for docsIetfQosParamSetTosOrMask. The IP TOS octet as originally defined in RFC 791 has been superseded by the 6-bit Differentiated Services Field (DSField, RFC 3260) and the 2-bit Explicit Congestion Notification Field (ECN field, RFC 3168). Network operators SHOULD avoid specifying values of docsIetfQosServiceClassTosAndMask and docsIetfQosServiceClassTosOrMask that would result in the modification of the ECN bits. In particular, operators should not use values of docsIetfQosServiceClassTosAndMask that have either of the least-significant two bits set to 0. Similarly, operators should not use values of docsIetfQosServiceClassTosOrMask that have either of the least-significant two bits set to 1.")


class _DocsIetfQosServiceClassDirection_Type(DocsIetfQosRfMacIfDirection):
    """Custom type docsIetfQosServiceClassDirection based on DocsIetfQosRfMacIfDirection"""
    defaultValue = 2


_DocsIetfQosServiceClassDirection_Type.__name__ = "DocsIetfQosRfMacIfDirection"
_DocsIetfQosServiceClassDirection_Object = MibTableColumn
docsIetfQosServiceClassDirection = _DocsIetfQosServiceClassDirection_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 22),
    _DocsIetfQosServiceClassDirection_Type()
)
docsIetfQosServiceClassDirection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassDirection.setDescription("Specifies whether the service class template applies to upstream or downstream service flows.")


class _DocsIetfQosServiceClassStorageType_Type(StorageType):
    """Custom type docsIetfQosServiceClassStorageType based on StorageType"""
    defaultValue = 3


_DocsIetfQosServiceClassStorageType_Type.__name__ = "StorageType"
_DocsIetfQosServiceClassStorageType_Object = MibTableColumn
docsIetfQosServiceClassStorageType = _DocsIetfQosServiceClassStorageType_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 23),
    _DocsIetfQosServiceClassStorageType_Type()
)
docsIetfQosServiceClassStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassStorageType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassStorageType.setDescription("This object defines whether this row is kept in volatile storage and lost upon reboot or whether it is backed up by non-volatile or permanent storage. 'permanent' entries need not allow writable access to any object.")


class _DocsIetfQosServiceClassDSCPOverwrite_Type(DscpOrAny):
    """Custom type docsIetfQosServiceClassDSCPOverwrite based on DscpOrAny"""
    defaultValue = -1


_DocsIetfQosServiceClassDSCPOverwrite_Type.__name__ = "DscpOrAny"
_DocsIetfQosServiceClassDSCPOverwrite_Object = MibTableColumn
docsIetfQosServiceClassDSCPOverwrite = _DocsIetfQosServiceClassDSCPOverwrite_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 8, 1, 24),
    _DocsIetfQosServiceClassDSCPOverwrite_Type()
)
docsIetfQosServiceClassDSCPOverwrite.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassDSCPOverwrite.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassDSCPOverwrite.setReference("RFC 3168, The Addition of Explicit Congestion Notification (ECN) to IP; RFC 3260, New Terminology and Clarifications for Diffserv.")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassDSCPOverwrite.setDescription("This object allows the overwrite of the DSCP field per RFC 3260. If this object is -1, then the corresponding entry's docsIetfQosServiceClassTosAndMask value MUST be 'FF'H and docsIetfQosServiceClassTosOrMask MUST be '00'H. Otherwise, this object is in the range of 0..63, and the corresponding entry's docsIetfQosServiceClassTosAndMask value MUST be '03'H and the docsIetfQosServiceClassTosOrMask MUST be this object's value shifted left by two bit positions.")
_DocsIetfQosServiceClassPolicyTable_Object = MibTable
docsIetfQosServiceClassPolicyTable = _DocsIetfQosServiceClassPolicyTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 9)
)
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyTable.setReference("SP-RFIv2.0-I06-040804, Appendix E.2.1")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyTable.setDescription("This table describes the set of DOCSIS-QOS Service Class Policies. This table is an adjunct to the docsDevFilterPolicy table. Entries in the docsDevFilterPolicy table can point to specific rows in this table. This table permits mapping a packet to a service class name of an active service flow so long as a classifier does not exist at a higher priority.")
_DocsIetfQosServiceClassPolicyEntry_Object = MibTableRow
docsIetfQosServiceClassPolicyEntry = _DocsIetfQosServiceClassPolicyEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 9, 1)
)
docsIetfQosServiceClassPolicyEntry.setIndexNames(
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassPolicyIndex"),
)
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyEntry.setDescription("A service class name policy entry.")


class _DocsIetfQosServiceClassPolicyIndex_Type(Unsigned32):
    """Custom type docsIetfQosServiceClassPolicyIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_DocsIetfQosServiceClassPolicyIndex_Type.__name__ = "Unsigned32"
_DocsIetfQosServiceClassPolicyIndex_Object = MibTableColumn
docsIetfQosServiceClassPolicyIndex = _DocsIetfQosServiceClassPolicyIndex_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 9, 1, 1),
    _DocsIetfQosServiceClassPolicyIndex_Type()
)
docsIetfQosServiceClassPolicyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyIndex.setDescription("Index value to identify an entry in this table uniquely.")
_DocsIetfQosServiceClassPolicyName_Type = SnmpAdminString
_DocsIetfQosServiceClassPolicyName_Object = MibTableColumn
docsIetfQosServiceClassPolicyName = _DocsIetfQosServiceClassPolicyName_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 9, 1, 2),
    _DocsIetfQosServiceClassPolicyName_Type()
)
docsIetfQosServiceClassPolicyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyName.setReference("SP-RFIv2.0-I06-040804, Appendix E.2.1")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyName.setDescription("Service Class Name to identify the name of the service class flow to which the packet should be directed.")


class _DocsIetfQosServiceClassPolicyRulePriority_Type(Integer32):
    """Custom type docsIetfQosServiceClassPolicyRulePriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIetfQosServiceClassPolicyRulePriority_Type.__name__ = "Integer32"
_DocsIetfQosServiceClassPolicyRulePriority_Object = MibTableColumn
docsIetfQosServiceClassPolicyRulePriority = _DocsIetfQosServiceClassPolicyRulePriority_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 9, 1, 3),
    _DocsIetfQosServiceClassPolicyRulePriority_Type()
)
docsIetfQosServiceClassPolicyRulePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyRulePriority.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyRulePriority.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.1.3.5")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyRulePriority.setDescription("Service Class Policy rule priority for the entry.")
_DocsIetfQosServiceClassPolicyStatus_Type = RowStatus
_DocsIetfQosServiceClassPolicyStatus_Object = MibTableColumn
docsIetfQosServiceClassPolicyStatus = _DocsIetfQosServiceClassPolicyStatus_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 9, 1, 4),
    _DocsIetfQosServiceClassPolicyStatus_Type()
)
docsIetfQosServiceClassPolicyStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyStatus.setDescription("Used to create or delete rows in this table. This object should not be deleted if it is referenced by an entry in docsDevFilterPolicy. The reference should be deleted first. There is no restriction on the ability to change values in this row while the row is active. Inactive rows need not be timed out.")


class _DocsIetfQosServiceClassPolicyStorageType_Type(StorageType):
    """Custom type docsIetfQosServiceClassPolicyStorageType based on StorageType"""
    defaultValue = 3


_DocsIetfQosServiceClassPolicyStorageType_Type.__name__ = "StorageType"
_DocsIetfQosServiceClassPolicyStorageType_Object = MibTableColumn
docsIetfQosServiceClassPolicyStorageType = _DocsIetfQosServiceClassPolicyStorageType_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 9, 1, 5),
    _DocsIetfQosServiceClassPolicyStorageType_Type()
)
docsIetfQosServiceClassPolicyStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyStorageType.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassPolicyStorageType.setDescription("This object defines whether this row is kept in volatile storage and lost upon reboot or whether it is backed up by non-volatile or permanent storage. 'permanent' entries need not allow writable access to any object.")
_DocsIetfQosPHSTable_Object = MibTable
docsIetfQosPHSTable = _DocsIetfQosPHSTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 10)
)
if mibBuilder.loadTexts:
    docsIetfQosPHSTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPHSTable.setDescription("This table describes the set of payload header suppression entries.")
_DocsIetfQosPHSEntry_Object = MibTableRow
docsIetfQosPHSEntry = _DocsIetfQosPHSEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 10, 1)
)
docsIetfQosPHSEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowId"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosPktClassId"),
)
if mibBuilder.loadTexts:
    docsIetfQosPHSEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPHSEntry.setDescription("A payload header suppression entry. The ifIndex is an ifType of docsCableMaclayer(127). The index docsIetfQosServiceFlowId selects one service flow from the cable MAC layer interface. The docsIetfQosPktClassId index matches an index of the docsIetfQosPktClassTable.")


class _DocsIetfQosPHSField_Type(OctetString):
    """Custom type docsIetfQosPHSField based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_DocsIetfQosPHSField_Type.__name__ = "OctetString"
_DocsIetfQosPHSField_Object = MibTableColumn
docsIetfQosPHSField = _DocsIetfQosPHSField_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 10, 1, 1),
    _DocsIetfQosPHSField_Type()
)
docsIetfQosPHSField.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPHSField.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPHSField.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.10.1")
if mibBuilder.loadTexts:
    docsIetfQosPHSField.setDescription("Payload header suppression field defines the bytes of the header that must be suppressed/restored by the sending/receiving device. The number of octets in this object should be the same as the value of docsIetfQosPHSSize.")


class _DocsIetfQosPHSMask_Type(OctetString):
    """Custom type docsIetfQosPHSMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_DocsIetfQosPHSMask_Type.__name__ = "OctetString"
_DocsIetfQosPHSMask_Object = MibTableColumn
docsIetfQosPHSMask = _DocsIetfQosPHSMask_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 10, 1, 2),
    _DocsIetfQosPHSMask_Type()
)
docsIetfQosPHSMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPHSMask.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPHSMask.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.10.3")
if mibBuilder.loadTexts:
    docsIetfQosPHSMask.setDescription("Payload header suppression mask defines the bit mask that is used in combination with the docsIetfQosPHSField. It defines which bytes in the header must be suppressed/restored by the sending or receiving device. Each bit of this bit mask corresponds to a byte in the docsIetfQosPHSField, with the least significant bit corresponding to the first byte of the docsIetfQosPHSField. Each bit of the bit mask specifies whether the corresponding byte should be suppressed in the packet. A bit value of '1' indicates that the byte should be suppressed by the sending device and restored by the receiving device. A bit value of '0' indicates that the byte should not be suppressed by the sending device or restored by the receiving device. If the bit mask does not contain a bit for each byte in the docsIetfQosPHSField, then the bit mask is extended with bit values of '1' to be the necessary length.")


class _DocsIetfQosPHSSize_Type(Integer32):
    """Custom type docsIetfQosPHSSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIetfQosPHSSize_Type.__name__ = "Integer32"
_DocsIetfQosPHSSize_Object = MibTableColumn
docsIetfQosPHSSize = _DocsIetfQosPHSSize_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 10, 1, 3),
    _DocsIetfQosPHSSize_Type()
)
docsIetfQosPHSSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPHSSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPHSSize.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.10.4")
if mibBuilder.loadTexts:
    docsIetfQosPHSSize.setDescription("Payload header suppression size specifies the number of bytes in the header to be suppressed and restored. The value of this object must match the number of bytes in the docsIetfQosPHSField.")
_DocsIetfQosPHSVerify_Type = TruthValue
_DocsIetfQosPHSVerify_Object = MibTableColumn
docsIetfQosPHSVerify = _DocsIetfQosPHSVerify_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 10, 1, 4),
    _DocsIetfQosPHSVerify_Type()
)
docsIetfQosPHSVerify.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPHSVerify.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPHSVerify.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.10.5")
if mibBuilder.loadTexts:
    docsIetfQosPHSVerify.setDescription("Payload header suppression verification value. If 'true', the sender must verify docsIetfQosPHSField is the same as what is contained in the packet to be suppressed.")


class _DocsIetfQosPHSIndex_Type(Integer32):
    """Custom type docsIetfQosPHSIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_DocsIetfQosPHSIndex_Type.__name__ = "Integer32"
_DocsIetfQosPHSIndex_Object = MibTableColumn
docsIetfQosPHSIndex = _DocsIetfQosPHSIndex_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 10, 1, 5),
    _DocsIetfQosPHSIndex_Type()
)
docsIetfQosPHSIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosPHSIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosPHSIndex.setReference("SP-RFIv2.0-I06-040804, Appendix C.2.2.10.2")
if mibBuilder.loadTexts:
    docsIetfQosPHSIndex.setDescription("Payload header suppression index uniquely references the PHS rule for a given service flow.")
_DocsIetfQosCmtsMacToSrvFlowTable_Object = MibTable
docsIetfQosCmtsMacToSrvFlowTable = _DocsIetfQosCmtsMacToSrvFlowTable_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 11)
)
if mibBuilder.loadTexts:
    docsIetfQosCmtsMacToSrvFlowTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosCmtsMacToSrvFlowTable.setDescription("This table provides for referencing the service flows associated with a particular cable modem. This allows indexing into other docsIetfQos tables that are indexed by docsIetfQosServiceFlowId and ifIndex.")
_DocsIetfQosCmtsMacToSrvFlowEntry_Object = MibTableRow
docsIetfQosCmtsMacToSrvFlowEntry = _DocsIetfQosCmtsMacToSrvFlowEntry_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 11, 1)
)
docsIetfQosCmtsMacToSrvFlowEntry.setIndexNames(
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosCmtsCmMac"),
    (0, "DOCS-IETF-QOS-MIB", "docsIetfQosCmtsServiceFlowId"),
)
if mibBuilder.loadTexts:
    docsIetfQosCmtsMacToSrvFlowEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosCmtsMacToSrvFlowEntry.setDescription("An entry is created by CMTS for each service flow connected to this CMTS.")
_DocsIetfQosCmtsCmMac_Type = MacAddress
_DocsIetfQosCmtsCmMac_Object = MibTableColumn
docsIetfQosCmtsCmMac = _DocsIetfQosCmtsCmMac_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 11, 1, 1),
    _DocsIetfQosCmtsCmMac_Type()
)
docsIetfQosCmtsCmMac.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosCmtsCmMac.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosCmtsCmMac.setDescription("The MAC address for the referenced CM.")


class _DocsIetfQosCmtsServiceFlowId_Type(Unsigned32):
    """Custom type docsIetfQosCmtsServiceFlowId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsIetfQosCmtsServiceFlowId_Type.__name__ = "Unsigned32"
_DocsIetfQosCmtsServiceFlowId_Object = MibTableColumn
docsIetfQosCmtsServiceFlowId = _DocsIetfQosCmtsServiceFlowId_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 11, 1, 2),
    _DocsIetfQosCmtsServiceFlowId_Type()
)
docsIetfQosCmtsServiceFlowId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIetfQosCmtsServiceFlowId.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosCmtsServiceFlowId.setDescription("An index assigned to a service flow by CMTS.")
_DocsIetfQosCmtsIfIndex_Type = InterfaceIndex
_DocsIetfQosCmtsIfIndex_Object = MibTableColumn
docsIetfQosCmtsIfIndex = _DocsIetfQosCmtsIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 127, 1, 11, 1, 3),
    _DocsIetfQosCmtsIfIndex_Type()
)
docsIetfQosCmtsIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIetfQosCmtsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosCmtsIfIndex.setDescription("The ifIndex of ifType docsCableMacLayer(127) on the CMTS that is connected to the Cable Modem.")
_DocsIetfQosConformance_ObjectIdentity = ObjectIdentity
docsIetfQosConformance = _DocsIetfQosConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 127, 2)
)
_DocsIetfQosGroups_ObjectIdentity = ObjectIdentity
docsIetfQosGroups = _DocsIetfQosGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 127, 2, 1)
)
_DocsIetfQosCompliances_ObjectIdentity = ObjectIdentity
docsIetfQosCompliances = _DocsIetfQosCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 127, 2, 2)
)

# Managed Objects groups

docsIetfQosBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 127, 2, 1, 1)
)
docsIetfQosBaseGroup.setObjects(
      *(("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassDirection"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassPriority"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassIpTosLow"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassIpTosHigh"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassIpTosMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassIpProtocol"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassSourcePortStart"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassSourcePortEnd"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassDestPortStart"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassDestPortEnd"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassDestMacAddr"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassDestMacMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassSourceMacAddr"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassEnetProtocolType"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassEnetProtocol"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassUserPriLow"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassUserPriHigh"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassVlanId"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassStateActive"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassPkts"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassBitMap"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassInetAddressType"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassInetSourceAddr"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassInetSourceMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassInetDestAddr"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPktClassInetDestMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowSID"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowDirection"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowPrimary"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowPkts"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowOctets"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowTimeCreated"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowTimeActive"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowPHSUnknowns"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowPolicedDropPkts"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowPolicedDelayPkts"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDSAReqs"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDSARsps"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDSAAcks"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDSCReqs"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDSCRsps"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDSCAcks"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDSDReqs"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDSDRsps"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDynamicAdds"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDynamicAddFails"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDynamicChanges"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDynamicChangeFails"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDynamicDeletes"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDynamicDeleteFails"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDCCReqs"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDCCRsps"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDCCAcks"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDCCs"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosDCCFails"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPHSField"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPHSMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPHSSize"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPHSVerify"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosPHSIndex"))
)
if mibBuilder.loadTexts:
    docsIetfQosBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosBaseGroup.setDescription("Group of objects implemented in both Cable Modems and Cable Modem Termination Systems.")

docsIetfQosParamSetGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 127, 2, 1, 2)
)
docsIetfQosParamSetGroup.setObjects(
      *(("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetServiceClassName"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetPriority"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetMaxTrafficRate"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetMaxTrafficBurst"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetMinReservedRate"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetMinReservedPkt"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetActiveTimeout"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetAdmittedTimeout"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetMaxConcatBurst"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetSchedulingType"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetNomPollInterval"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetTolPollJitter"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetUnsolicitGrantSize"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetNomGrantInterval"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetTolGrantJitter"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetGrantsPerInterval"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetTosAndMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetTosOrMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetMaxLatency"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetRequestPolicyOct"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetBitMap"))
)
if mibBuilder.loadTexts:
    docsIetfQosParamSetGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosParamSetGroup.setDescription("Group of objects implemented in both Cable Modems and Cable Modem Termination Systems for QOS Parameter Sets.")

docsIetfQosCmtsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 127, 2, 1, 3)
)
docsIetfQosCmtsGroup.setObjects(
      *(("DOCS-IETF-QOS-MIB", "docsIetfQosUpstreamFragments"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosUpstreamFragDiscards"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosUpstreamConcatBursts"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogIfIndex"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogSFID"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogCmMac"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogPkts"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogOctets"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogTimeDeleted"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogTimeCreated"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogTimeActive"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogDirection"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogPrimary"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogServiceClassName"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogPolicedDropPkts"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogPolicedDelayPkts"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceFlowLogControl"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosCmtsIfIndex"))
)
if mibBuilder.loadTexts:
    docsIetfQosCmtsGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosCmtsGroup.setDescription("Group of objects implemented only in the CMTS.")

docsIetfQosSrvClassPolicyGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 127, 2, 1, 4)
)
docsIetfQosSrvClassPolicyGroup.setObjects(
      *(("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassPolicyName"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassPolicyRulePriority"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassPolicyStatus"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassPolicyStorageType"))
)
if mibBuilder.loadTexts:
    docsIetfQosSrvClassPolicyGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosSrvClassPolicyGroup.setDescription("Group of objects implemented in both Cable Modems and Cable Modem Termination Systems when supporting policy-based service flows.")

docsIetfQosServiceClassGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 127, 2, 1, 5)
)
docsIetfQosServiceClassGroup.setObjects(
      *(("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassStatus"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassPriority"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassMaxTrafficRate"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassMaxTrafficBurst"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassMinReservedRate"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassMinReservedPkt"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassMaxConcatBurst"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassNomPollInterval"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassTolPollJitter"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassUnsolicitGrantSize"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassNomGrantInterval"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassTolGrantJitter"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassGrantsPerInterval"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassMaxLatency"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassActiveTimeout"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassAdmittedTimeout"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassSchedulingType"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassRequestPolicy"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassTosAndMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassTosOrMask"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassDirection"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassStorageType"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassDSCPOverwrite"))
)
if mibBuilder.loadTexts:
    docsIetfQosServiceClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIetfQosServiceClassGroup.setDescription("Group of objects implemented only in Cable Modem Termination Systems when supporting expansion of Service Class Names in a QOS Parameter Set")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsIetfQosCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 127, 2, 2, 1)
)
docsIetfQosCompliance.setObjects(
      *(("DOCS-IETF-QOS-MIB", "docsIetfQosBaseGroup"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosCmtsGroup"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosParamSetGroup"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosSrvClassPolicyGroup"),
        ("DOCS-IETF-QOS-MIB", "docsIetfQosServiceClassGroup"))
)
if mibBuilder.loadTexts:
    docsIetfQosCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIetfQosCompliance.setDescription("The compliance statement for MCNS Cable Modems and Cable Modem Termination Systems that implement DOCSIS Service Flows.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-IETF-QOS-MIB",
    **{"DocsIetfQosRfMacIfDirection": DocsIetfQosRfMacIfDirection,
       "DocsIetfQosBitRate": DocsIetfQosBitRate,
       "DocsIetfQosSchedulingType": DocsIetfQosSchedulingType,
       "docsIetfQosMIB": docsIetfQosMIB,
       "docsIetfQosNotifications": docsIetfQosNotifications,
       "docsIetfQosMIBObjects": docsIetfQosMIBObjects,
       "docsIetfQosPktClassTable": docsIetfQosPktClassTable,
       "docsIetfQosPktClassEntry": docsIetfQosPktClassEntry,
       "docsIetfQosPktClassId": docsIetfQosPktClassId,
       "docsIetfQosPktClassDirection": docsIetfQosPktClassDirection,
       "docsIetfQosPktClassPriority": docsIetfQosPktClassPriority,
       "docsIetfQosPktClassIpTosLow": docsIetfQosPktClassIpTosLow,
       "docsIetfQosPktClassIpTosHigh": docsIetfQosPktClassIpTosHigh,
       "docsIetfQosPktClassIpTosMask": docsIetfQosPktClassIpTosMask,
       "docsIetfQosPktClassIpProtocol": docsIetfQosPktClassIpProtocol,
       "docsIetfQosPktClassInetAddressType": docsIetfQosPktClassInetAddressType,
       "docsIetfQosPktClassInetSourceAddr": docsIetfQosPktClassInetSourceAddr,
       "docsIetfQosPktClassInetSourceMask": docsIetfQosPktClassInetSourceMask,
       "docsIetfQosPktClassInetDestAddr": docsIetfQosPktClassInetDestAddr,
       "docsIetfQosPktClassInetDestMask": docsIetfQosPktClassInetDestMask,
       "docsIetfQosPktClassSourcePortStart": docsIetfQosPktClassSourcePortStart,
       "docsIetfQosPktClassSourcePortEnd": docsIetfQosPktClassSourcePortEnd,
       "docsIetfQosPktClassDestPortStart": docsIetfQosPktClassDestPortStart,
       "docsIetfQosPktClassDestPortEnd": docsIetfQosPktClassDestPortEnd,
       "docsIetfQosPktClassDestMacAddr": docsIetfQosPktClassDestMacAddr,
       "docsIetfQosPktClassDestMacMask": docsIetfQosPktClassDestMacMask,
       "docsIetfQosPktClassSourceMacAddr": docsIetfQosPktClassSourceMacAddr,
       "docsIetfQosPktClassEnetProtocolType": docsIetfQosPktClassEnetProtocolType,
       "docsIetfQosPktClassEnetProtocol": docsIetfQosPktClassEnetProtocol,
       "docsIetfQosPktClassUserPriLow": docsIetfQosPktClassUserPriLow,
       "docsIetfQosPktClassUserPriHigh": docsIetfQosPktClassUserPriHigh,
       "docsIetfQosPktClassVlanId": docsIetfQosPktClassVlanId,
       "docsIetfQosPktClassStateActive": docsIetfQosPktClassStateActive,
       "docsIetfQosPktClassPkts": docsIetfQosPktClassPkts,
       "docsIetfQosPktClassBitMap": docsIetfQosPktClassBitMap,
       "docsIetfQosParamSetTable": docsIetfQosParamSetTable,
       "docsIetfQosParamSetEntry": docsIetfQosParamSetEntry,
       "docsIetfQosParamSetServiceClassName": docsIetfQosParamSetServiceClassName,
       "docsIetfQosParamSetPriority": docsIetfQosParamSetPriority,
       "docsIetfQosParamSetMaxTrafficRate": docsIetfQosParamSetMaxTrafficRate,
       "docsIetfQosParamSetMaxTrafficBurst": docsIetfQosParamSetMaxTrafficBurst,
       "docsIetfQosParamSetMinReservedRate": docsIetfQosParamSetMinReservedRate,
       "docsIetfQosParamSetMinReservedPkt": docsIetfQosParamSetMinReservedPkt,
       "docsIetfQosParamSetActiveTimeout": docsIetfQosParamSetActiveTimeout,
       "docsIetfQosParamSetAdmittedTimeout": docsIetfQosParamSetAdmittedTimeout,
       "docsIetfQosParamSetMaxConcatBurst": docsIetfQosParamSetMaxConcatBurst,
       "docsIetfQosParamSetSchedulingType": docsIetfQosParamSetSchedulingType,
       "docsIetfQosParamSetNomPollInterval": docsIetfQosParamSetNomPollInterval,
       "docsIetfQosParamSetTolPollJitter": docsIetfQosParamSetTolPollJitter,
       "docsIetfQosParamSetUnsolicitGrantSize": docsIetfQosParamSetUnsolicitGrantSize,
       "docsIetfQosParamSetNomGrantInterval": docsIetfQosParamSetNomGrantInterval,
       "docsIetfQosParamSetTolGrantJitter": docsIetfQosParamSetTolGrantJitter,
       "docsIetfQosParamSetGrantsPerInterval": docsIetfQosParamSetGrantsPerInterval,
       "docsIetfQosParamSetTosAndMask": docsIetfQosParamSetTosAndMask,
       "docsIetfQosParamSetTosOrMask": docsIetfQosParamSetTosOrMask,
       "docsIetfQosParamSetMaxLatency": docsIetfQosParamSetMaxLatency,
       "docsIetfQosParamSetType": docsIetfQosParamSetType,
       "docsIetfQosParamSetRequestPolicyOct": docsIetfQosParamSetRequestPolicyOct,
       "docsIetfQosParamSetBitMap": docsIetfQosParamSetBitMap,
       "docsIetfQosServiceFlowTable": docsIetfQosServiceFlowTable,
       "docsIetfQosServiceFlowEntry": docsIetfQosServiceFlowEntry,
       "docsIetfQosServiceFlowId": docsIetfQosServiceFlowId,
       "docsIetfQosServiceFlowSID": docsIetfQosServiceFlowSID,
       "docsIetfQosServiceFlowDirection": docsIetfQosServiceFlowDirection,
       "docsIetfQosServiceFlowPrimary": docsIetfQosServiceFlowPrimary,
       "docsIetfQosServiceFlowStatsTable": docsIetfQosServiceFlowStatsTable,
       "docsIetfQosServiceFlowStatsEntry": docsIetfQosServiceFlowStatsEntry,
       "docsIetfQosServiceFlowPkts": docsIetfQosServiceFlowPkts,
       "docsIetfQosServiceFlowOctets": docsIetfQosServiceFlowOctets,
       "docsIetfQosServiceFlowTimeCreated": docsIetfQosServiceFlowTimeCreated,
       "docsIetfQosServiceFlowTimeActive": docsIetfQosServiceFlowTimeActive,
       "docsIetfQosServiceFlowPHSUnknowns": docsIetfQosServiceFlowPHSUnknowns,
       "docsIetfQosServiceFlowPolicedDropPkts": docsIetfQosServiceFlowPolicedDropPkts,
       "docsIetfQosServiceFlowPolicedDelayPkts": docsIetfQosServiceFlowPolicedDelayPkts,
       "docsIetfQosUpstreamStatsTable": docsIetfQosUpstreamStatsTable,
       "docsIetfQosUpstreamStatsEntry": docsIetfQosUpstreamStatsEntry,
       "docsIetfQosSID": docsIetfQosSID,
       "docsIetfQosUpstreamFragments": docsIetfQosUpstreamFragments,
       "docsIetfQosUpstreamFragDiscards": docsIetfQosUpstreamFragDiscards,
       "docsIetfQosUpstreamConcatBursts": docsIetfQosUpstreamConcatBursts,
       "docsIetfQosDynamicServiceStatsTable": docsIetfQosDynamicServiceStatsTable,
       "docsIetfQosDynamicServiceStatsEntry": docsIetfQosDynamicServiceStatsEntry,
       "docsIetfQosIfDirection": docsIetfQosIfDirection,
       "docsIetfQosDSAReqs": docsIetfQosDSAReqs,
       "docsIetfQosDSARsps": docsIetfQosDSARsps,
       "docsIetfQosDSAAcks": docsIetfQosDSAAcks,
       "docsIetfQosDSCReqs": docsIetfQosDSCReqs,
       "docsIetfQosDSCRsps": docsIetfQosDSCRsps,
       "docsIetfQosDSCAcks": docsIetfQosDSCAcks,
       "docsIetfQosDSDReqs": docsIetfQosDSDReqs,
       "docsIetfQosDSDRsps": docsIetfQosDSDRsps,
       "docsIetfQosDynamicAdds": docsIetfQosDynamicAdds,
       "docsIetfQosDynamicAddFails": docsIetfQosDynamicAddFails,
       "docsIetfQosDynamicChanges": docsIetfQosDynamicChanges,
       "docsIetfQosDynamicChangeFails": docsIetfQosDynamicChangeFails,
       "docsIetfQosDynamicDeletes": docsIetfQosDynamicDeletes,
       "docsIetfQosDynamicDeleteFails": docsIetfQosDynamicDeleteFails,
       "docsIetfQosDCCReqs": docsIetfQosDCCReqs,
       "docsIetfQosDCCRsps": docsIetfQosDCCRsps,
       "docsIetfQosDCCAcks": docsIetfQosDCCAcks,
       "docsIetfQosDCCs": docsIetfQosDCCs,
       "docsIetfQosDCCFails": docsIetfQosDCCFails,
       "docsIetfQosServiceFlowLogTable": docsIetfQosServiceFlowLogTable,
       "docsIetfQosServiceFlowLogEntry": docsIetfQosServiceFlowLogEntry,
       "docsIetfQosServiceFlowLogIndex": docsIetfQosServiceFlowLogIndex,
       "docsIetfQosServiceFlowLogIfIndex": docsIetfQosServiceFlowLogIfIndex,
       "docsIetfQosServiceFlowLogSFID": docsIetfQosServiceFlowLogSFID,
       "docsIetfQosServiceFlowLogCmMac": docsIetfQosServiceFlowLogCmMac,
       "docsIetfQosServiceFlowLogPkts": docsIetfQosServiceFlowLogPkts,
       "docsIetfQosServiceFlowLogOctets": docsIetfQosServiceFlowLogOctets,
       "docsIetfQosServiceFlowLogTimeDeleted": docsIetfQosServiceFlowLogTimeDeleted,
       "docsIetfQosServiceFlowLogTimeCreated": docsIetfQosServiceFlowLogTimeCreated,
       "docsIetfQosServiceFlowLogTimeActive": docsIetfQosServiceFlowLogTimeActive,
       "docsIetfQosServiceFlowLogDirection": docsIetfQosServiceFlowLogDirection,
       "docsIetfQosServiceFlowLogPrimary": docsIetfQosServiceFlowLogPrimary,
       "docsIetfQosServiceFlowLogServiceClassName": docsIetfQosServiceFlowLogServiceClassName,
       "docsIetfQosServiceFlowLogPolicedDropPkts": docsIetfQosServiceFlowLogPolicedDropPkts,
       "docsIetfQosServiceFlowLogPolicedDelayPkts": docsIetfQosServiceFlowLogPolicedDelayPkts,
       "docsIetfQosServiceFlowLogControl": docsIetfQosServiceFlowLogControl,
       "docsIetfQosServiceClassTable": docsIetfQosServiceClassTable,
       "docsIetfQosServiceClassEntry": docsIetfQosServiceClassEntry,
       "docsIetfQosServiceClassName": docsIetfQosServiceClassName,
       "docsIetfQosServiceClassStatus": docsIetfQosServiceClassStatus,
       "docsIetfQosServiceClassPriority": docsIetfQosServiceClassPriority,
       "docsIetfQosServiceClassMaxTrafficRate": docsIetfQosServiceClassMaxTrafficRate,
       "docsIetfQosServiceClassMaxTrafficBurst": docsIetfQosServiceClassMaxTrafficBurst,
       "docsIetfQosServiceClassMinReservedRate": docsIetfQosServiceClassMinReservedRate,
       "docsIetfQosServiceClassMinReservedPkt": docsIetfQosServiceClassMinReservedPkt,
       "docsIetfQosServiceClassMaxConcatBurst": docsIetfQosServiceClassMaxConcatBurst,
       "docsIetfQosServiceClassNomPollInterval": docsIetfQosServiceClassNomPollInterval,
       "docsIetfQosServiceClassTolPollJitter": docsIetfQosServiceClassTolPollJitter,
       "docsIetfQosServiceClassUnsolicitGrantSize": docsIetfQosServiceClassUnsolicitGrantSize,
       "docsIetfQosServiceClassNomGrantInterval": docsIetfQosServiceClassNomGrantInterval,
       "docsIetfQosServiceClassTolGrantJitter": docsIetfQosServiceClassTolGrantJitter,
       "docsIetfQosServiceClassGrantsPerInterval": docsIetfQosServiceClassGrantsPerInterval,
       "docsIetfQosServiceClassMaxLatency": docsIetfQosServiceClassMaxLatency,
       "docsIetfQosServiceClassActiveTimeout": docsIetfQosServiceClassActiveTimeout,
       "docsIetfQosServiceClassAdmittedTimeout": docsIetfQosServiceClassAdmittedTimeout,
       "docsIetfQosServiceClassSchedulingType": docsIetfQosServiceClassSchedulingType,
       "docsIetfQosServiceClassRequestPolicy": docsIetfQosServiceClassRequestPolicy,
       "docsIetfQosServiceClassTosAndMask": docsIetfQosServiceClassTosAndMask,
       "docsIetfQosServiceClassTosOrMask": docsIetfQosServiceClassTosOrMask,
       "docsIetfQosServiceClassDirection": docsIetfQosServiceClassDirection,
       "docsIetfQosServiceClassStorageType": docsIetfQosServiceClassStorageType,
       "docsIetfQosServiceClassDSCPOverwrite": docsIetfQosServiceClassDSCPOverwrite,
       "docsIetfQosServiceClassPolicyTable": docsIetfQosServiceClassPolicyTable,
       "docsIetfQosServiceClassPolicyEntry": docsIetfQosServiceClassPolicyEntry,
       "docsIetfQosServiceClassPolicyIndex": docsIetfQosServiceClassPolicyIndex,
       "docsIetfQosServiceClassPolicyName": docsIetfQosServiceClassPolicyName,
       "docsIetfQosServiceClassPolicyRulePriority": docsIetfQosServiceClassPolicyRulePriority,
       "docsIetfQosServiceClassPolicyStatus": docsIetfQosServiceClassPolicyStatus,
       "docsIetfQosServiceClassPolicyStorageType": docsIetfQosServiceClassPolicyStorageType,
       "docsIetfQosPHSTable": docsIetfQosPHSTable,
       "docsIetfQosPHSEntry": docsIetfQosPHSEntry,
       "docsIetfQosPHSField": docsIetfQosPHSField,
       "docsIetfQosPHSMask": docsIetfQosPHSMask,
       "docsIetfQosPHSSize": docsIetfQosPHSSize,
       "docsIetfQosPHSVerify": docsIetfQosPHSVerify,
       "docsIetfQosPHSIndex": docsIetfQosPHSIndex,
       "docsIetfQosCmtsMacToSrvFlowTable": docsIetfQosCmtsMacToSrvFlowTable,
       "docsIetfQosCmtsMacToSrvFlowEntry": docsIetfQosCmtsMacToSrvFlowEntry,
       "docsIetfQosCmtsCmMac": docsIetfQosCmtsCmMac,
       "docsIetfQosCmtsServiceFlowId": docsIetfQosCmtsServiceFlowId,
       "docsIetfQosCmtsIfIndex": docsIetfQosCmtsIfIndex,
       "docsIetfQosConformance": docsIetfQosConformance,
       "docsIetfQosGroups": docsIetfQosGroups,
       "docsIetfQosBaseGroup": docsIetfQosBaseGroup,
       "docsIetfQosParamSetGroup": docsIetfQosParamSetGroup,
       "docsIetfQosCmtsGroup": docsIetfQosCmtsGroup,
       "docsIetfQosSrvClassPolicyGroup": docsIetfQosSrvClassPolicyGroup,
       "docsIetfQosServiceClassGroup": docsIetfQosServiceClassGroup,
       "docsIetfQosCompliances": docsIetfQosCompliances,
       "docsIetfQosCompliance": docsIetfQosCompliance}
)
