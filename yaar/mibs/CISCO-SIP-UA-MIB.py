# SNMP MIB module (CISCO-SIP-UA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SIP-UA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:03:32 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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

(DisplayString,
 PhysAddress,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSipUaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152)
)
if mibBuilder.loadTexts:
    ciscoSipUaMIB.setRevisions(
        ("2006-10-05 00:00",
         "2004-02-19 00:00",
         "2002-05-08 00:00",
         "2001-10-05 00:00",
         "2001-09-07 00:00",
         "2001-08-21 00:00",
         "2001-08-02 00:00",
         "2001-06-07 00:00",
         "2001-03-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSipUaMIB.setLastUpdated("200610050000Z")
if mibBuilder.loadTexts:
    ciscoSipUaMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSipUaMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sip@cisco.com")
if mibBuilder.loadTexts:
    ciscoSipUaMIB.setDescription("Cisco User Agent Session Initiation Protocol (SIP) MIB module. SIP is an application-layer signalling protocol for creating, modifying and terminating multimedia sessions with one or more participants. These sessions include Internet multimedia conferences and Internet telephone calls. SIP is defined in RFC 2543 (March 1999). This MIB is defined for the management of SIP User Agents (UAs). A User Agent is an application which contains both a User Agent Client (UAC) and a User Agent Server (UAS). A UAC is an application that initiates a SIP request. A UAS is an application that contacts the user when a SIP request is received and that returns a response on behalf of the user. The response accepts, rejects, or redirects the request. A SIP transaction occurs between a client and a server and comprises all messages from the first request sent from the client to the server up to a final (non-1xx) response sent from the server to the client.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CSipStatusCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "A textual convention reflecting a SIP response status code value."


class CSipMethodStr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )

    if mibBuilder.loadTexts:
        description = "A textual convention reflecting SIP methods supported by this user agent. SIP methods are case-sensitive. Therefore, objects using this textual convention must also have values that are case-sensitive. All SIP methods must be represented as all upper case ASCII strings. For example, 'INVITE'."


# MIB Managed Objects in the order of their OIDs

_CiscoSipUaMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSipUaMIBNotifs = _CiscoSipUaMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 0)
)
_CiscoSipUaMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSipUaMIBObjects = _CiscoSipUaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1)
)
_CSipCfg_ObjectIdentity = ObjectIdentity
cSipCfg = _CSipCfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1)
)
_CSipCfgBase_ObjectIdentity = ObjectIdentity
cSipCfgBase = _CSipCfgBase_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1)
)
_CSipCfgVersion_Type = SnmpAdminString
_CSipCfgVersion_Object = MibScalar
cSipCfgVersion = _CSipCfgVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 1),
    _CSipCfgVersion_Type()
)
cSipCfgVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipCfgVersion.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgVersion.setDescription("This object will reflect the version of SIP supported by this user agent. It will follow the same format as SIP version information contained in the SIP messages generated by this user agent. For example, user agents supporting SIP version 2 will return 'SIP/2.0' as dictated by RFC 2543.")


class _CSipCfgTransport_Type(Integer32):
    """Custom type cSipCfgTransport based on Integer32"""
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
        *(("udp", 1),
          ("tcp", 2),
          ("udpAndTcp", 3),
          ("disabled", 4),
          ("tls", 5))
    )


_CSipCfgTransport_Type.__name__ = "Integer32"
_CSipCfgTransport_Object = MibScalar
cSipCfgTransport = _CSipCfgTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 2),
    _CSipCfgTransport_Type()
)
cSipCfgTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTransport.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTransport.setDescription("This object specifies the transport protocol the SIP user agent will use to receive SIP messages. A value of 'disabled' indicates that the UA will not receive any SIP messages.")
_CSipCfgUserLocationServerAddr_Type = SnmpAdminString
_CSipCfgUserLocationServerAddr_Object = MibScalar
cSipCfgUserLocationServerAddr = _CSipCfgUserLocationServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 3),
    _CSipCfgUserLocationServerAddr_Type()
)
cSipCfgUserLocationServerAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgUserLocationServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgUserLocationServerAddr.setDescription("This object specifies address of the User Location Server (ULS) being used to resolve the location of end points. This could be a Domain Name Server (DNS) or a SIP proxy/redirect server. The format of the address follows the IETF service location protocol. The syntax is as follows: mapping-type:type-specific-syntax the mapping-type specifies a scheme for mapping the matching dial string to a target server. The type-specific-syntax is exactly that, something that the particular mapping scheme can understand. For example, Session target Meaning ipv4:171.68.13.55:1006 The session target is the IP version 4 address of 171.68.13.55 and port 1006. dns:pots.cisco.com The session target is the IP host with dns name pots.cisco.com. The valid Mapping type definitions for the peer follow: ipv4 - Syntax: ipv4:w.x.y.z:port or ipv4:w.x.y.z dns - Syntax: dns:host.domain.")


class _CSipCfgMaxForwards_Type(Integer32):
    """Custom type cSipCfgMaxForwards based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_CSipCfgMaxForwards_Type.__name__ = "Integer32"
_CSipCfgMaxForwards_Object = MibScalar
cSipCfgMaxForwards = _CSipCfgMaxForwards_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 4),
    _CSipCfgMaxForwards_Type()
)
cSipCfgMaxForwards.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgMaxForwards.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSipCfgMaxForwards.setDescription("This object may be used with any SIP method to limit the number of proxies that can forward the request to the next downstream server.")


class _CSipCfgBindSrcAddrInterface_Type(InterfaceIndexOrZero):
    """Custom type cSipCfgBindSrcAddrInterface based on InterfaceIndexOrZero"""
    defaultValue = 0


_CSipCfgBindSrcAddrInterface_Type.__name__ = "InterfaceIndexOrZero"
_CSipCfgBindSrcAddrInterface_Object = MibScalar
cSipCfgBindSrcAddrInterface = _CSipCfgBindSrcAddrInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 5),
    _CSipCfgBindSrcAddrInterface_Type()
)
cSipCfgBindSrcAddrInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgBindSrcAddrInterface.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSipCfgBindSrcAddrInterface.setDescription("This object may specify the interface where the source IP address used in SIP signalling or media packets is configured. A value of 0 means that there is no specific source address configured and in this case the best local IP address will be chosen by the system.")


class _CSipCfgBindSrcAddrScope_Type(Integer32):
    """Custom type cSipCfgBindSrcAddrScope based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("all", 1),
          ("control", 2))
    )


_CSipCfgBindSrcAddrScope_Type.__name__ = "Integer32"
_CSipCfgBindSrcAddrScope_Object = MibScalar
cSipCfgBindSrcAddrScope = _CSipCfgBindSrcAddrScope_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 6),
    _CSipCfgBindSrcAddrScope_Type()
)
cSipCfgBindSrcAddrScope.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgBindSrcAddrScope.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSipCfgBindSrcAddrScope.setDescription("This object specifies the scope of packets to which the source IP address of the interface designated by cSipCfgBindSrcAddrInterface will be bound. A value of 'all' means the IP address will be bound to both SIP signalling and media packets. A value of 'control' means the IP address will only be bound to SIP signalling packets. If cSipCfgBindSrcAddrInterface is set to 0, the value of this object has no meaning.")


class _CSipCfgDnsSrvQueryStringFormat_Type(Integer32):
    """Custom type cSipCfgDnsSrvQueryStringFormat based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("v1", 1),
          ("v2", 2))
    )


_CSipCfgDnsSrvQueryStringFormat_Type.__name__ = "Integer32"
_CSipCfgDnsSrvQueryStringFormat_Object = MibScalar
cSipCfgDnsSrvQueryStringFormat = _CSipCfgDnsSrvQueryStringFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 7),
    _CSipCfgDnsSrvQueryStringFormat_Type()
)
cSipCfgDnsSrvQueryStringFormat.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgDnsSrvQueryStringFormat.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgDnsSrvQueryStringFormat.setDescription("This object specifies the format of the prefix used by the system for DNS SRV queries. v1 : RFC 2052 format - 'protocol.transport.' v2 : RFC 2782 format - '_protocol._transport.' This object allows backward compatibility with systems only supporting RFC 2052 format.")


class _CSipCfgRedirectionDisabled_Type(TruthValue):
    """Custom type cSipCfgRedirectionDisabled based on TruthValue"""
    defaultValue = 2


_CSipCfgRedirectionDisabled_Type.__name__ = "TruthValue"
_CSipCfgRedirectionDisabled_Object = MibScalar
cSipCfgRedirectionDisabled = _CSipCfgRedirectionDisabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 8),
    _CSipCfgRedirectionDisabled_Type()
)
cSipCfgRedirectionDisabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRedirectionDisabled.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRedirectionDisabled.setDescription("This object specifies how call redirection (3xx) is handled by the user agent. If 'false', the user agent's treatment of incoming 3xx class response messages is as defined in RFC 2543. That is, the user agent uses the Contact header(s) from the 3xx response to reinitiate another INVITE transaction to the user's new location. The call is redirected. If 'true', the user agent treats incoming 3xx response messages as 4xx (client error) class response messages. In this case, the call is not redirected, instead it is released with the appropriate PSTN cause code. The mapping of SIP 3xx response status codes to 4xx response status codes is as follows: 300 Multiple Choices -> 410 Gone 301 Moved Permanently -> 410 Gone 302 Moved Temporarily -> 480 Temporarily Unavailable 305 User Proxy -> 410 Gone 380 Alternative Service -> 410 Gone Any other 3xx -> 410 Gone")
_CSipCfgEarlyMediaTable_Object = MibTable
cSipCfgEarlyMediaTable = _CSipCfgEarlyMediaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 9)
)
if mibBuilder.loadTexts:
    cSipCfgEarlyMediaTable.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgEarlyMediaTable.setDescription("This table contains configuration for Early Media Cut Through. The configuration controls how the SIP user agent will process 1xx (Provisional) SIP response messages that contain Session Definition Protocol (SDP) payloads.")
_CSipCfgEarlyMediaEntry_Object = MibTableRow
cSipCfgEarlyMediaEntry = _CSipCfgEarlyMediaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 9, 1)
)
cSipCfgEarlyMediaEntry.setIndexNames(
    (0, "CISCO-SIP-UA-MIB", "cSipCfgEarlyMediaStatusCodeIndex"),
)
if mibBuilder.loadTexts:
    cSipCfgEarlyMediaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgEarlyMediaEntry.setDescription("A row in the cSipCfgEarlyMediaTable. A row is accessible with a Provisional (1xx) status code value (eg, 180) and provides an object for the enabling or disabling of the Early Media Cut Through functionality.")
_CSipCfgEarlyMediaStatusCodeIndex_Type = CSipStatusCode
_CSipCfgEarlyMediaStatusCodeIndex_Object = MibTableColumn
cSipCfgEarlyMediaStatusCodeIndex = _CSipCfgEarlyMediaStatusCodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 9, 1, 1),
    _CSipCfgEarlyMediaStatusCodeIndex_Type()
)
cSipCfgEarlyMediaStatusCodeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSipCfgEarlyMediaStatusCodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgEarlyMediaStatusCodeIndex.setDescription("A unique identifier of a row in this table and a valid SIP status code.")


class _CSipCfgEarlyMediaCutThruDisabled_Type(TruthValue):
    """Custom type cSipCfgEarlyMediaCutThruDisabled based on TruthValue"""
    defaultValue = 2


_CSipCfgEarlyMediaCutThruDisabled_Type.__name__ = "TruthValue"
_CSipCfgEarlyMediaCutThruDisabled_Object = MibTableColumn
cSipCfgEarlyMediaCutThruDisabled = _CSipCfgEarlyMediaCutThruDisabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 9, 1, 2),
    _CSipCfgEarlyMediaCutThruDisabled_Type()
)
cSipCfgEarlyMediaCutThruDisabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgEarlyMediaCutThruDisabled.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgEarlyMediaCutThruDisabled.setDescription("This object specifies whether Early Media Cut Through is enabled or disabled for the SIP response messages with status codes that match cSipCfgEarlyMediaStatusCodeIndex. If 'true', early media cut through is disabled, and the user agent will process the message as though it did not contain any SDP payload. If 'false', early media cut through is enabled, and the user agent will process the message similar to a 183 (Session Progress) and cut through for early media. The assumption being that the SDP is an indication that the far end is going to send early media.")


class _CSipCfgSymNatEnabled_Type(TruthValue):
    """Custom type cSipCfgSymNatEnabled based on TruthValue"""
    defaultValue = 2


_CSipCfgSymNatEnabled_Type.__name__ = "TruthValue"
_CSipCfgSymNatEnabled_Object = MibScalar
cSipCfgSymNatEnabled = _CSipCfgSymNatEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 10),
    _CSipCfgSymNatEnabled_Type()
)
cSipCfgSymNatEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgSymNatEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgSymNatEnabled.setDescription("This object specifies whether remote media checks for Symmetric Network Address Translation (NAT) is enabled or disabled. If 'true', remote media checks are enabled. The gateway will have the ability to open a Real Time Transport Protocol (RTP) session with the remote end and then update (modify) the existing RTP session's remote address/port (raddr:rport) with the source address and port of the actual media packet received. This would be triggered for only those calls where the Session Description Protocol (SDP) received by the gateway has an indication to do so. If 'false', remote media checks are disabled.")


class _CSipCfgSymNatDirectionRole_Type(Integer32):
    """Custom type cSipCfgSymNatDirectionRole based on Integer32"""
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
        *(("none", 1),
          ("passive", 2),
          ("active", 3))
    )


_CSipCfgSymNatDirectionRole_Type.__name__ = "Integer32"
_CSipCfgSymNatDirectionRole_Object = MibScalar
cSipCfgSymNatDirectionRole = _CSipCfgSymNatDirectionRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 11),
    _CSipCfgSymNatDirectionRole_Type()
)
cSipCfgSymNatDirectionRole.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgSymNatDirectionRole.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgSymNatDirectionRole.setDescription("This object specifies the value of the 'a=direction:<role>' SDP attribute supported by the user agent. The direction attribute is used to describe the role of the user agent (as an endpoint for a connection-oriented media stream) in the connection setup procedure. none : No role is specified. passive : The user agent will advertise itself as a 'passive' entity (inside the NAT) in the SDP. active : The user agent will advertise itself as a 'active' entity (outside the NAT) in the SDP.")
_CSipCfgBindSourceAddrTable_Object = MibTable
cSipCfgBindSourceAddrTable = _CSipCfgBindSourceAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 12)
)
if mibBuilder.loadTexts:
    cSipCfgBindSourceAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgBindSourceAddrTable.setDescription("This table contains configuration for binding the scope of packets to the particular ethernet interface. The scope for the packets can be specified as either 'signalling' or 'media' packets. The ethernet interface shall be specified by the interface index. The table shall be indexed based on the scope.")
_CSipCfgBindSourceAddrEntry_Object = MibTableRow
cSipCfgBindSourceAddrEntry = _CSipCfgBindSourceAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 12, 1)
)
cSipCfgBindSourceAddrEntry.setIndexNames(
    (0, "CISCO-SIP-UA-MIB", "cSipCfgBindSourceAddrScope"),
)
if mibBuilder.loadTexts:
    cSipCfgBindSourceAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgBindSourceAddrEntry.setDescription("A row in the cSipCfgBindSourceAddrTable. A row is accessible with the scope of packets to which the source IP address of the interface designated by cSipCfgBindSourceAddrInterface will be bound.")


class _CSipCfgBindSourceAddrScope_Type(Integer32):
    """Custom type cSipCfgBindSourceAddrScope based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("media", 1),
          ("control", 2))
    )


_CSipCfgBindSourceAddrScope_Type.__name__ = "Integer32"
_CSipCfgBindSourceAddrScope_Object = MibTableColumn
cSipCfgBindSourceAddrScope = _CSipCfgBindSourceAddrScope_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 12, 1, 1),
    _CSipCfgBindSourceAddrScope_Type()
)
cSipCfgBindSourceAddrScope.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSipCfgBindSourceAddrScope.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgBindSourceAddrScope.setDescription("A unique identifier of a row in this table and specifies the scope of packets to which the source IP address of the interface designated by cSipCfgBindSourceAddrInterface will be bound.")


class _CSipCfgBindSourceAddrInterface_Type(InterfaceIndexOrZero):
    """Custom type cSipCfgBindSourceAddrInterface based on InterfaceIndexOrZero"""
    defaultValue = 0


_CSipCfgBindSourceAddrInterface_Type.__name__ = "InterfaceIndexOrZero"
_CSipCfgBindSourceAddrInterface_Object = MibTableColumn
cSipCfgBindSourceAddrInterface = _CSipCfgBindSourceAddrInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 12, 1, 2),
    _CSipCfgBindSourceAddrInterface_Type()
)
cSipCfgBindSourceAddrInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgBindSourceAddrInterface.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgBindSourceAddrInterface.setDescription("This object may specify the interface where the source IP address used in SIP signalling or media packets is configured. A value of 0 means that there is no specific source address configured and in this case the best local IP address will be chosen by the system.")


class _CSipCfgSuspendResumeEnabled_Type(TruthValue):
    """Custom type cSipCfgSuspendResumeEnabled based on TruthValue"""
    defaultValue = 1


_CSipCfgSuspendResumeEnabled_Type.__name__ = "TruthValue"
_CSipCfgSuspendResumeEnabled_Object = MibScalar
cSipCfgSuspendResumeEnabled = _CSipCfgSuspendResumeEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 13),
    _CSipCfgSuspendResumeEnabled_Type()
)
cSipCfgSuspendResumeEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgSuspendResumeEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgSuspendResumeEnabled.setDescription("This object specifies if support for handling Suspend/Resume events from the switch is enabled or not. If 'true', the user agent on getting a Suspend will notify the remote agent by sending it a re-invite with a hold SDP. Similarly, when the Gateway receives a Resume, it will initiate a re-invite with the original SDP and unhold the call. If 'false', the user agent will not initiate any re-invites on receiving Suspend/Resume events, basically it won't be putting the call on hold or off hold.")


class _CSipCfgOfferCallHold_Type(Integer32):
    """Custom type cSipCfgOfferCallHold based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("directionAttr", 1),
          ("connAddr", 2))
    )


_CSipCfgOfferCallHold_Type.__name__ = "Integer32"
_CSipCfgOfferCallHold_Object = MibScalar
cSipCfgOfferCallHold = _CSipCfgOfferCallHold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 14),
    _CSipCfgOfferCallHold_Type()
)
cSipCfgOfferCallHold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgOfferCallHold.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgOfferCallHold.setDescription("This object specifies how the SIP gateway would initiate call hold requests. directionAttr: The user agent will use the direction attribute such as a=sendonly or a=inactive in the sdp to initiate call hold requests. connAddr: The user agent will use 0.0.0.0 connection address to specify Call Hold.")


class _CSipCfgReasonHeaderOveride_Type(TruthValue):
    """Custom type cSipCfgReasonHeaderOveride based on TruthValue"""
    defaultValue = 2


_CSipCfgReasonHeaderOveride_Type.__name__ = "TruthValue"
_CSipCfgReasonHeaderOveride_Object = MibScalar
cSipCfgReasonHeaderOveride = _CSipCfgReasonHeaderOveride_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 15),
    _CSipCfgReasonHeaderOveride_Type()
)
cSipCfgReasonHeaderOveride.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgReasonHeaderOveride.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgReasonHeaderOveride.setDescription("This object specifies that the Reason header overrides SIP status code mapping table.")


class _CSipCfgMaximumForwards_Type(Integer32):
    """Custom type cSipCfgMaximumForwards based on Integer32"""
    defaultValue = 70

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 70),
    )


_CSipCfgMaximumForwards_Type.__name__ = "Integer32"
_CSipCfgMaximumForwards_Object = MibScalar
cSipCfgMaximumForwards = _CSipCfgMaximumForwards_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 16),
    _CSipCfgMaximumForwards_Type()
)
cSipCfgMaximumForwards.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgMaximumForwards.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgMaximumForwards.setDescription("This object may be used with any SIP method to limit the number of proxies that can forward the request to the next downstream server.")
_CSipCfgKeepalivePrimaryTarget_Type = SnmpAdminString
_CSipCfgKeepalivePrimaryTarget_Object = MibScalar
cSipCfgKeepalivePrimaryTarget = _CSipCfgKeepalivePrimaryTarget_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 17),
    _CSipCfgKeepalivePrimaryTarget_Type()
)
cSipCfgKeepalivePrimaryTarget.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgKeepalivePrimaryTarget.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgKeepalivePrimaryTarget.setDescription("This object specifies dns of the local host dns:pots.cisco.com The session target is the IP host with dns name pots.cisco.com. The valid Mapping type definitions for the peer follow: dns - Syntax: dns:host.domain.")


class _CSipCfgKeepalivePrimaryTransport_Type(Integer32):
    """Custom type cSipCfgKeepalivePrimaryTransport based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("tcp", 1),
          ("udp", 2),
          ("tls", 3))
    )


_CSipCfgKeepalivePrimaryTransport_Type.__name__ = "Integer32"
_CSipCfgKeepalivePrimaryTransport_Object = MibScalar
cSipCfgKeepalivePrimaryTransport = _CSipCfgKeepalivePrimaryTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 18),
    _CSipCfgKeepalivePrimaryTransport_Type()
)
cSipCfgKeepalivePrimaryTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgKeepalivePrimaryTransport.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgKeepalivePrimaryTransport.setDescription("This object specifies the keepalive message transport type")
_CSipCfgKeepaliveSecondaryTarget_Type = SnmpAdminString
_CSipCfgKeepaliveSecondaryTarget_Object = MibScalar
cSipCfgKeepaliveSecondaryTarget = _CSipCfgKeepaliveSecondaryTarget_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 19),
    _CSipCfgKeepaliveSecondaryTarget_Type()
)
cSipCfgKeepaliveSecondaryTarget.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgKeepaliveSecondaryTarget.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgKeepaliveSecondaryTarget.setDescription("This object specifies dns of the local host dns:pots.cisco.com The session target is the IP host with dns name pots.cisco.com. The valid Mapping type definitions for the peer follow: dns - Syntax: dns:host.domain.")


class _CSipCfgKeepaliveSecondaryTransport_Type(Integer32):
    """Custom type cSipCfgKeepaliveSecondaryTransport based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("tcp", 1),
          ("udp", 2),
          ("tls", 3))
    )


_CSipCfgKeepaliveSecondaryTransport_Type.__name__ = "Integer32"
_CSipCfgKeepaliveSecondaryTransport_Object = MibScalar
cSipCfgKeepaliveSecondaryTransport = _CSipCfgKeepaliveSecondaryTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 20),
    _CSipCfgKeepaliveSecondaryTransport_Type()
)
cSipCfgKeepaliveSecondaryTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgKeepaliveSecondaryTransport.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgKeepaliveSecondaryTransport.setDescription("This object specifies the keepalive message transport type")


class _CSipCfgKeepaliveTrigger_Type(Integer32):
    """Custom type cSipCfgKeepaliveTrigger based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgKeepaliveTrigger_Type.__name__ = "Integer32"
_CSipCfgKeepaliveTrigger_Object = MibScalar
cSipCfgKeepaliveTrigger = _CSipCfgKeepaliveTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 21),
    _CSipCfgKeepaliveTrigger_Type()
)
cSipCfgKeepaliveTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgKeepaliveTrigger.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgKeepaliveTrigger.setDescription("This object specifies number of keepalive responses to un-busy voice-ports")
_CSipCfgPermitHost_Type = SnmpAdminString
_CSipCfgPermitHost_Object = MibScalar
cSipCfgPermitHost = _CSipCfgPermitHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 22),
    _CSipCfgPermitHost_Type()
)
cSipCfgPermitHost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPermitHost.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPermitHost.setDescription("This object specifies dns of the hostnames allowed dns:pots.cisco.com The session target is the IP host with dns name pots.cisco.com. The valid Mapping type definitions for the peer follow: dns - Syntax: dns:host.domain.")
_CSipCfgPrimaryRegistrarServer_Type = SnmpAdminString
_CSipCfgPrimaryRegistrarServer_Object = MibScalar
cSipCfgPrimaryRegistrarServer = _CSipCfgPrimaryRegistrarServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 23),
    _CSipCfgPrimaryRegistrarServer_Type()
)
cSipCfgPrimaryRegistrarServer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPrimaryRegistrarServer.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPrimaryRegistrarServer.setDescription("This object specifies dns of the local host dns:pots.cisco.com The session target is the IP host with dns name pots.cisco.com. The valid Mapping type definitions for the peer follow: dns - Syntax: dns:host.domain.")


class _CSipCfgPrimaryRegistrarScheme_Type(Integer32):
    """Custom type cSipCfgPrimaryRegistrarScheme based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sip", 1),
          ("sips", 2))
    )


_CSipCfgPrimaryRegistrarScheme_Type.__name__ = "Integer32"
_CSipCfgPrimaryRegistrarScheme_Object = MibScalar
cSipCfgPrimaryRegistrarScheme = _CSipCfgPrimaryRegistrarScheme_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 24),
    _CSipCfgPrimaryRegistrarScheme_Type()
)
cSipCfgPrimaryRegistrarScheme.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPrimaryRegistrarScheme.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPrimaryRegistrarScheme.setDescription("This object specifies the SIP URL scheme the SIP user agent will use for SIP registrar")


class _CSipCfgPrimaryRegistrarExpires_Type(Integer32):
    """Custom type cSipCfgPrimaryRegistrarExpires based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CSipCfgPrimaryRegistrarExpires_Type.__name__ = "Integer32"
_CSipCfgPrimaryRegistrarExpires_Object = MibScalar
cSipCfgPrimaryRegistrarExpires = _CSipCfgPrimaryRegistrarExpires_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 25),
    _CSipCfgPrimaryRegistrarExpires_Type()
)
cSipCfgPrimaryRegistrarExpires.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPrimaryRegistrarExpires.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPrimaryRegistrarExpires.setDescription("Expires value for Registrar")


class _CSipCfgPrimaryRegistrarTransport_Type(Integer32):
    """Custom type cSipCfgPrimaryRegistrarTransport based on Integer32"""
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
        *(("udp", 1),
          ("tcp", 2),
          ("tls", 3))
    )


_CSipCfgPrimaryRegistrarTransport_Type.__name__ = "Integer32"
_CSipCfgPrimaryRegistrarTransport_Object = MibScalar
cSipCfgPrimaryRegistrarTransport = _CSipCfgPrimaryRegistrarTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 26),
    _CSipCfgPrimaryRegistrarTransport_Type()
)
cSipCfgPrimaryRegistrarTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPrimaryRegistrarTransport.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPrimaryRegistrarTransport.setDescription("This object specifies the transport protocol the SIP user agent will use for SIP registrar")
_CSipCfgSecondaryRegistrarServer_Type = SnmpAdminString
_CSipCfgSecondaryRegistrarServer_Object = MibScalar
cSipCfgSecondaryRegistrarServer = _CSipCfgSecondaryRegistrarServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 27),
    _CSipCfgSecondaryRegistrarServer_Type()
)
cSipCfgSecondaryRegistrarServer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgSecondaryRegistrarServer.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgSecondaryRegistrarServer.setDescription("This object specifies dns of the local host dns:pots.cisco.com The session target is the IP host with dns name pots.cisco.com. The valid Mapping type definitions for the peer follow: dns - Syntax: dns:host.domain.")


class _CSipCfgSecondaryRegistrarScheme_Type(Integer32):
    """Custom type cSipCfgSecondaryRegistrarScheme based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sip", 1),
          ("sips", 2))
    )


_CSipCfgSecondaryRegistrarScheme_Type.__name__ = "Integer32"
_CSipCfgSecondaryRegistrarScheme_Object = MibScalar
cSipCfgSecondaryRegistrarScheme = _CSipCfgSecondaryRegistrarScheme_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 28),
    _CSipCfgSecondaryRegistrarScheme_Type()
)
cSipCfgSecondaryRegistrarScheme.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgSecondaryRegistrarScheme.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgSecondaryRegistrarScheme.setDescription("This object specifies the SIP URL scheme the SIP user agent will use for SIP registrar")


class _CSipCfgSecondaryRegistrarExpires_Type(Integer32):
    """Custom type cSipCfgSecondaryRegistrarExpires based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CSipCfgSecondaryRegistrarExpires_Type.__name__ = "Integer32"
_CSipCfgSecondaryRegistrarExpires_Object = MibScalar
cSipCfgSecondaryRegistrarExpires = _CSipCfgSecondaryRegistrarExpires_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 29),
    _CSipCfgSecondaryRegistrarExpires_Type()
)
cSipCfgSecondaryRegistrarExpires.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgSecondaryRegistrarExpires.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgSecondaryRegistrarExpires.setDescription("Expires value for Registrar")


class _CSipCfgSecondaryRegistrarTransport_Type(Integer32):
    """Custom type cSipCfgSecondaryRegistrarTransport based on Integer32"""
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
        *(("udp", 1),
          ("tcp", 2),
          ("tls", 3))
    )


_CSipCfgSecondaryRegistrarTransport_Type.__name__ = "Integer32"
_CSipCfgSecondaryRegistrarTransport_Object = MibScalar
cSipCfgSecondaryRegistrarTransport = _CSipCfgSecondaryRegistrarTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 1, 30),
    _CSipCfgSecondaryRegistrarTransport_Type()
)
cSipCfgSecondaryRegistrarTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgSecondaryRegistrarTransport.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgSecondaryRegistrarTransport.setDescription("This object specifies the transport protocol the SIP user agent will use for SIP registrar")
_CSipCfgTimer_ObjectIdentity = ObjectIdentity
cSipCfgTimer = _CSipCfgTimer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2)
)


class _CSipCfgTimerTrying_Type(Integer32):
    """Custom type cSipCfgTimerTrying based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerTrying_Type.__name__ = "Integer32"
_CSipCfgTimerTrying_Object = MibScalar
cSipCfgTimerTrying = _CSipCfgTimerTrying_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 1),
    _CSipCfgTimerTrying_Type()
)
cSipCfgTimerTrying.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerTrying.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerTrying.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerTrying.setDescription("This object specifies the time a user agent will wait to receive a provisional response to a INVITE before resending the INVITE.")


class _CSipCfgTimerExpires_Type(Integer32):
    """Custom type cSipCfgTimerExpires based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60000, 300000),
    )


_CSipCfgTimerExpires_Type.__name__ = "Integer32"
_CSipCfgTimerExpires_Object = MibScalar
cSipCfgTimerExpires = _CSipCfgTimerExpires_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 2),
    _CSipCfgTimerExpires_Type()
)
cSipCfgTimerExpires.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerExpires.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerExpires.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerExpires.setDescription("This object specifies the time a user agent will wait to receive a final response to a INVITE before cancelling the transaction.")


class _CSipCfgTimerConnect_Type(Integer32):
    """Custom type cSipCfgTimerConnect based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerConnect_Type.__name__ = "Integer32"
_CSipCfgTimerConnect_Object = MibScalar
cSipCfgTimerConnect = _CSipCfgTimerConnect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 3),
    _CSipCfgTimerConnect_Type()
)
cSipCfgTimerConnect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerConnect.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerConnect.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerConnect.setDescription("This object specifies the time a user agent will wait to receive an ACK confirmation a session is established.")


class _CSipCfgTimerDisconnect_Type(Integer32):
    """Custom type cSipCfgTimerDisconnect based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerDisconnect_Type.__name__ = "Integer32"
_CSipCfgTimerDisconnect_Object = MibScalar
cSipCfgTimerDisconnect = _CSipCfgTimerDisconnect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 4),
    _CSipCfgTimerDisconnect_Type()
)
cSipCfgTimerDisconnect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerDisconnect.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerDisconnect.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerDisconnect.setDescription("This object specifies the time a user agent will wait to receive an BYE confirmation a session is disconnected.")


class _CSipCfgTimerPrack_Type(Integer32):
    """Custom type cSipCfgTimerPrack based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerPrack_Type.__name__ = "Integer32"
_CSipCfgTimerPrack_Object = MibScalar
cSipCfgTimerPrack = _CSipCfgTimerPrack_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 5),
    _CSipCfgTimerPrack_Type()
)
cSipCfgTimerPrack.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerPrack.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerPrack.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerPrack.setDescription("This object specifies the time a user agent will wait for a final response before retransmitting the PRACK (PRovisional ACKnowledgment).")


class _CSipCfgTimerComet_Type(Integer32):
    """Custom type cSipCfgTimerComet based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerComet_Type.__name__ = "Integer32"
_CSipCfgTimerComet_Object = MibScalar
cSipCfgTimerComet = _CSipCfgTimerComet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 6),
    _CSipCfgTimerComet_Type()
)
cSipCfgTimerComet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerComet.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerComet.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerComet.setDescription("This object specifies the time a user agent will wait for a final response before retransmitting the COMET (COndition MET).")


class _CSipCfgTimerReliableRsp_Type(Integer32):
    """Custom type cSipCfgTimerReliableRsp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerReliableRsp_Type.__name__ = "Integer32"
_CSipCfgTimerReliableRsp_Object = MibScalar
cSipCfgTimerReliableRsp = _CSipCfgTimerReliableRsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 7),
    _CSipCfgTimerReliableRsp_Type()
)
cSipCfgTimerReliableRsp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerReliableRsp.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerReliableRsp.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerReliableRsp.setDescription("This object specifies the amount of time to wait for a PRACK before retransmitting the reliable 1xx response.")


class _CSipCfgTimerNotify_Type(Integer32):
    """Custom type cSipCfgTimerNotify based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerNotify_Type.__name__ = "Integer32"
_CSipCfgTimerNotify_Object = MibScalar
cSipCfgTimerNotify = _CSipCfgTimerNotify_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 8),
    _CSipCfgTimerNotify_Type()
)
cSipCfgTimerNotify.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerNotify.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerNotify.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerNotify.setDescription("This object specifies the amount of time to wait for a final response before retransmitting the Notify.")


class _CSipCfgTimerRefer_Type(Integer32):
    """Custom type cSipCfgTimerRefer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerRefer_Type.__name__ = "Integer32"
_CSipCfgTimerRefer_Object = MibScalar
cSipCfgTimerRefer = _CSipCfgTimerRefer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 9),
    _CSipCfgTimerRefer_Type()
)
cSipCfgTimerRefer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerRefer.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerRefer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerRefer.setDescription("This object specifies the amount of time to wait for a final response before retransmitting the Refer.")


class _CSipCfgTimerSessionTimer_Type(Integer32):
    """Custom type cSipCfgTimerSessionTimer based on Integer32"""
    defaultValue = 1800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CSipCfgTimerSessionTimer_Type.__name__ = "Integer32"
_CSipCfgTimerSessionTimer_Object = MibScalar
cSipCfgTimerSessionTimer = _CSipCfgTimerSessionTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 10),
    _CSipCfgTimerSessionTimer_Type()
)
cSipCfgTimerSessionTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerSessionTimer.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerSessionTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cSipCfgTimerSessionTimer.setDescription("This object specifies the value of the Min-SE header for INVITE messages originated by this user agent and the minimum value of the Session-Expires headers for INVITE messages received by this user agent. Any Session-Expires headers received with a value below this object's value will be rejected with a 422 client error response message. Setting this object to a value less than 600 is valid, but the possibly of excessive re-INVITES and the impact of those messages should be fully understood and considered an acceptable risk.")


class _CSipCfgTimerHold_Type(Integer32):
    """Custom type cSipCfgTimerHold based on Integer32"""
    defaultValue = 2880

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(15, 2880),
    )


_CSipCfgTimerHold_Type.__name__ = "Integer32"
_CSipCfgTimerHold_Object = MibScalar
cSipCfgTimerHold = _CSipCfgTimerHold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 11),
    _CSipCfgTimerHold_Type()
)
cSipCfgTimerHold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerHold.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerHold.setUnits("minutes")
if mibBuilder.loadTexts:
    cSipCfgTimerHold.setDescription("This object specifies the amount of time to wait before disconnecting a call already on hold. A value of 0 specifies that this functionality is disabled.")


class _CSipCfgTimerInfo_Type(Integer32):
    """Custom type cSipCfgTimerInfo based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CSipCfgTimerInfo_Type.__name__ = "Integer32"
_CSipCfgTimerInfo_Object = MibScalar
cSipCfgTimerInfo = _CSipCfgTimerInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 12),
    _CSipCfgTimerInfo_Type()
)
cSipCfgTimerInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerInfo.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerInfo.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerInfo.setDescription("This object specifies the amount of time to wait for a 200ok response before retransmitting the Info.")


class _CSipCfgTimerConnectionAging_Type(Integer32):
    """Custom type cSipCfgTimerConnectionAging based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 30),
    )


_CSipCfgTimerConnectionAging_Type.__name__ = "Integer32"
_CSipCfgTimerConnectionAging_Object = MibScalar
cSipCfgTimerConnectionAging = _CSipCfgTimerConnectionAging_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 13),
    _CSipCfgTimerConnectionAging_Type()
)
cSipCfgTimerConnectionAging.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerConnectionAging.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerConnectionAging.setUnits("minutes")
if mibBuilder.loadTexts:
    cSipCfgTimerConnectionAging.setDescription("This object specifies the amount of time to wait before aging out a TCP/UDP connection.")


class _CSipCfgTimerBufferInvite_Type(Integer32):
    """Custom type cSipCfgTimerBufferInvite based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(50, 5000),
    )


_CSipCfgTimerBufferInvite_Type.__name__ = "Integer32"
_CSipCfgTimerBufferInvite_Object = MibScalar
cSipCfgTimerBufferInvite = _CSipCfgTimerBufferInvite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 14),
    _CSipCfgTimerBufferInvite_Type()
)
cSipCfgTimerBufferInvite.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerBufferInvite.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerBufferInvite.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerBufferInvite.setDescription("This object specifies the amount of time to buffer the INVITE while waiting for display name info in the Facility. A value of 0 means that the INVITE wouldn't be buffered waiting for the display name info in the Facility.")


class _CSipCfgTimerOptions_Type(Integer32):
    """Custom type cSipCfgTimerOptions based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1200),
    )


_CSipCfgTimerOptions_Type.__name__ = "Integer32"
_CSipCfgTimerOptions_Object = MibScalar
cSipCfgTimerOptions = _CSipCfgTimerOptions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 15),
    _CSipCfgTimerOptions_Type()
)
cSipCfgTimerOptions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerOptions.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerOptions.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSipCfgTimerOptions.setDescription("This object specifies the amount of time to wait for a 200ok response before retransmitting the Options.")


class _CSipCfgTimerkeepaliveActive_Type(Integer32):
    """Custom type cSipCfgTimerkeepaliveActive based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 600),
    )


_CSipCfgTimerkeepaliveActive_Type.__name__ = "Integer32"
_CSipCfgTimerkeepaliveActive_Object = MibScalar
cSipCfgTimerkeepaliveActive = _CSipCfgTimerkeepaliveActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 16),
    _CSipCfgTimerkeepaliveActive_Type()
)
cSipCfgTimerkeepaliveActive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerkeepaliveActive.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerkeepaliveActive.setUnits("seconds")
if mibBuilder.loadTexts:
    cSipCfgTimerkeepaliveActive.setDescription("This object specifies the amount of time to wait keepalive message")


class _CSipCfgTimerKeepaliveDown_Type(Integer32):
    """Custom type cSipCfgTimerKeepaliveDown based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CSipCfgTimerKeepaliveDown_Type.__name__ = "Integer32"
_CSipCfgTimerKeepaliveDown_Object = MibScalar
cSipCfgTimerKeepaliveDown = _CSipCfgTimerKeepaliveDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 2, 17),
    _CSipCfgTimerKeepaliveDown_Type()
)
cSipCfgTimerKeepaliveDown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgTimerKeepaliveDown.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgTimerKeepaliveDown.setUnits("seconds")
if mibBuilder.loadTexts:
    cSipCfgTimerKeepaliveDown.setDescription("This object specifies the amount of time to wait keepalive message")
_CSipCfgRetry_ObjectIdentity = ObjectIdentity
cSipCfgRetry = _CSipCfgRetry_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3)
)


class _CSipCfgRetryInvite_Type(Integer32):
    """Custom type cSipCfgRetryInvite based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryInvite_Type.__name__ = "Integer32"
_CSipCfgRetryInvite_Object = MibScalar
cSipCfgRetryInvite = _CSipCfgRetryInvite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 1),
    _CSipCfgRetryInvite_Type()
)
cSipCfgRetryInvite.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryInvite.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryInvite.setDescription("This object specifies the number of times a user agent will retry sending a INVITE request.")


class _CSipCfgRetryBye_Type(Integer32):
    """Custom type cSipCfgRetryBye based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryBye_Type.__name__ = "Integer32"
_CSipCfgRetryBye_Object = MibScalar
cSipCfgRetryBye = _CSipCfgRetryBye_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 2),
    _CSipCfgRetryBye_Type()
)
cSipCfgRetryBye.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryBye.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryBye.setDescription("This object specifies the number of times a user agent will retry sending a BYE request.")


class _CSipCfgRetryCancel_Type(Integer32):
    """Custom type cSipCfgRetryCancel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryCancel_Type.__name__ = "Integer32"
_CSipCfgRetryCancel_Object = MibScalar
cSipCfgRetryCancel = _CSipCfgRetryCancel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 3),
    _CSipCfgRetryCancel_Type()
)
cSipCfgRetryCancel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryCancel.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryCancel.setDescription("This object specifies the number of times a user agent will retry sending a CANCEL request.")


class _CSipCfgRetryRegister_Type(Integer32):
    """Custom type cSipCfgRetryRegister based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryRegister_Type.__name__ = "Integer32"
_CSipCfgRetryRegister_Object = MibScalar
cSipCfgRetryRegister = _CSipCfgRetryRegister_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 4),
    _CSipCfgRetryRegister_Type()
)
cSipCfgRetryRegister.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryRegister.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryRegister.setDescription("This object specifies the number of times a user agent will retry sending a REGISTER request.")


class _CSipCfgRetryResponse_Type(Integer32):
    """Custom type cSipCfgRetryResponse based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryResponse_Type.__name__ = "Integer32"
_CSipCfgRetryResponse_Object = MibScalar
cSipCfgRetryResponse = _CSipCfgRetryResponse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 5),
    _CSipCfgRetryResponse_Type()
)
cSipCfgRetryResponse.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryResponse.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryResponse.setDescription("This object specifies the number of times a user agent will retry sending a Response and expecting a ACK.")


class _CSipCfgRetryPrack_Type(Integer32):
    """Custom type cSipCfgRetryPrack based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryPrack_Type.__name__ = "Integer32"
_CSipCfgRetryPrack_Object = MibScalar
cSipCfgRetryPrack = _CSipCfgRetryPrack_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 6),
    _CSipCfgRetryPrack_Type()
)
cSipCfgRetryPrack.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryPrack.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryPrack.setDescription("This object specifies the number of times a user agent will retry sending a PRACK (PRovisional ACKnowledgement).")


class _CSipCfgRetryComet_Type(Integer32):
    """Custom type cSipCfgRetryComet based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryComet_Type.__name__ = "Integer32"
_CSipCfgRetryComet_Object = MibScalar
cSipCfgRetryComet = _CSipCfgRetryComet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 7),
    _CSipCfgRetryComet_Type()
)
cSipCfgRetryComet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryComet.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryComet.setDescription("This object specifies the number of times a user agent will retry sending a COMET (COndition MET).")


class _CSipCfgRetryReliableRsp_Type(Integer32):
    """Custom type cSipCfgRetryReliableRsp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryReliableRsp_Type.__name__ = "Integer32"
_CSipCfgRetryReliableRsp_Object = MibScalar
cSipCfgRetryReliableRsp = _CSipCfgRetryReliableRsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 8),
    _CSipCfgRetryReliableRsp_Type()
)
cSipCfgRetryReliableRsp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryReliableRsp.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryReliableRsp.setDescription("This object specifies the number of times a user agent will retry sending a reliable response.")


class _CSipCfgRetryNotify_Type(Integer32):
    """Custom type cSipCfgRetryNotify based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryNotify_Type.__name__ = "Integer32"
_CSipCfgRetryNotify_Object = MibScalar
cSipCfgRetryNotify = _CSipCfgRetryNotify_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 9),
    _CSipCfgRetryNotify_Type()
)
cSipCfgRetryNotify.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryNotify.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryNotify.setDescription("This object specifies the number of times a user agent will retry sending a Notify request.")


class _CSipCfgRetryRefer_Type(Integer32):
    """Custom type cSipCfgRetryRefer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryRefer_Type.__name__ = "Integer32"
_CSipCfgRetryRefer_Object = MibScalar
cSipCfgRetryRefer = _CSipCfgRetryRefer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 10),
    _CSipCfgRetryRefer_Type()
)
cSipCfgRetryRefer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryRefer.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryRefer.setDescription("This object specifies the number of times a user agent will retry sending a Refer request.")


class _CSipCfgRetryInfo_Type(Integer32):
    """Custom type cSipCfgRetryInfo based on Integer32"""
    defaultValue = 6

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryInfo_Type.__name__ = "Integer32"
_CSipCfgRetryInfo_Object = MibScalar
cSipCfgRetryInfo = _CSipCfgRetryInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 11),
    _CSipCfgRetryInfo_Type()
)
cSipCfgRetryInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryInfo.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryInfo.setDescription("This object specifies the number of times a user agent will retry sending a Info request.")


class _CSipCfgRetrySubscribe_Type(Integer32):
    """Custom type cSipCfgRetrySubscribe based on Integer32"""
    defaultValue = 6

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetrySubscribe_Type.__name__ = "Integer32"
_CSipCfgRetrySubscribe_Object = MibScalar
cSipCfgRetrySubscribe = _CSipCfgRetrySubscribe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 12),
    _CSipCfgRetrySubscribe_Type()
)
cSipCfgRetrySubscribe.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetrySubscribe.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetrySubscribe.setDescription("This object specifies the number of times a user agent will retry sending a Subscribe request.")


class _CSipCfgRetryOptions_Type(Integer32):
    """Custom type cSipCfgRetryOptions based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryOptions_Type.__name__ = "Integer32"
_CSipCfgRetryOptions_Object = MibScalar
cSipCfgRetryOptions = _CSipCfgRetryOptions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 13),
    _CSipCfgRetryOptions_Type()
)
cSipCfgRetryOptions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryOptions.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryOptions.setDescription("This object specifies the number of times a user agent will retry sending a Options request.")


class _CSipCfgRetryKeepaliveDown_Type(Integer32):
    """Custom type cSipCfgRetryKeepaliveDown based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryKeepaliveDown_Type.__name__ = "Integer32"
_CSipCfgRetryKeepaliveDown_Object = MibScalar
cSipCfgRetryKeepaliveDown = _CSipCfgRetryKeepaliveDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 14),
    _CSipCfgRetryKeepaliveDown_Type()
)
cSipCfgRetryKeepaliveDown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryKeepaliveDown.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryKeepaliveDown.setDescription("This object specifies the number of times a user agent will retry sending a KeepAlive active request.")


class _CSipCfgRetryKeepaliveActive_Type(Integer32):
    """Custom type cSipCfgRetryKeepaliveActive based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CSipCfgRetryKeepaliveActive_Type.__name__ = "Integer32"
_CSipCfgRetryKeepaliveActive_Object = MibScalar
cSipCfgRetryKeepaliveActive = _CSipCfgRetryKeepaliveActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 3, 15),
    _CSipCfgRetryKeepaliveActive_Type()
)
cSipCfgRetryKeepaliveActive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgRetryKeepaliveActive.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgRetryKeepaliveActive.setDescription("This object specifies the number of times a user agent will retry sending a KeepAlive Down request.")
_CSipCfgPeer_ObjectIdentity = ObjectIdentity
cSipCfgPeer = _CSipCfgPeer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4)
)
_CSipCfgPeerTable_Object = MibTable
cSipCfgPeerTable = _CSipCfgPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cSipCfgPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerTable.setDescription("This table contains per dial-peer SIP related configuration. The table is a sparse table of dial-peer information. This means, it only reflects dial-peers being used for SIP. A dial-peer is being used for SIP if the value of cvVoIPPeerCfgSessionProtocol (CISCO-VOICE-DIAL-CONTROL-MIB) is 'sip'. Dial-peers are not created or destroyed via this table. Only SIP related configuration can be performed via this table once the dial-peer exists in the system and is visible in this table.")
_CSipCfgPeerEntry_Object = MibTableRow
cSipCfgPeerEntry = _CSipCfgPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1)
)
cSipCfgPeerEntry.setIndexNames(
    (0, "CISCO-SIP-UA-MIB", "cSipCfgPeerIndex"),
)
if mibBuilder.loadTexts:
    cSipCfgPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerEntry.setDescription("A row in the cSipCfgPeerTable.")


class _CSipCfgPeerIndex_Type(Integer32):
    """Custom type cSipCfgPeerIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CSipCfgPeerIndex_Type.__name__ = "Integer32"
_CSipCfgPeerIndex_Object = MibTableColumn
cSipCfgPeerIndex = _CSipCfgPeerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 1),
    _CSipCfgPeerIndex_Type()
)
cSipCfgPeerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSipCfgPeerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerIndex.setDescription("An arbitrary index that uniquely identifies a dial-peer configured for SIP.")


class _CSipCfgPeerOutSessionTransport_Type(Integer32):
    """Custom type cSipCfgPeerOutSessionTransport based on Integer32"""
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
        *(("system", 1),
          ("udp", 2),
          ("tcp", 3),
          ("tls", 4))
    )


_CSipCfgPeerOutSessionTransport_Type.__name__ = "Integer32"
_CSipCfgPeerOutSessionTransport_Object = MibTableColumn
cSipCfgPeerOutSessionTransport = _CSipCfgPeerOutSessionTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 2),
    _CSipCfgPeerOutSessionTransport_Type()
)
cSipCfgPeerOutSessionTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerOutSessionTransport.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerOutSessionTransport.setDescription("This object specifies the session transport protocol that will be used by this dial-peer for outbound SIP messages. The value 'system' is the default and indicates that this dial-peer should use the value set by cSipCfgOutSessionTransport instead.")


class _CSipCfgPeerReliable1xxRspStr_Type(SnmpAdminString):
    """Custom type cSipCfgPeerReliable1xxRspStr based on SnmpAdminString"""
    defaultValue = OctetString("100rel")


_CSipCfgPeerReliable1xxRspStr_Type.__name__ = "SnmpAdminString"
_CSipCfgPeerReliable1xxRspStr_Object = MibTableColumn
cSipCfgPeerReliable1xxRspStr = _CSipCfgPeerReliable1xxRspStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 3),
    _CSipCfgPeerReliable1xxRspStr_Type()
)
cSipCfgPeerReliable1xxRspStr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerReliable1xxRspStr.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerReliable1xxRspStr.setDescription("This object specifies the string that will be placed in either the Supported or Require SIP header, as specified by cSipCfgPeerReliable1xxRspHdr.")


class _CSipCfgPeerReliable1xxRspHdr_Type(Integer32):
    """Custom type cSipCfgPeerReliable1xxRspHdr based on Integer32"""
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
        *(("system", 1),
          ("supported", 2),
          ("require", 3),
          ("disabled", 4))
    )


_CSipCfgPeerReliable1xxRspHdr_Type.__name__ = "Integer32"
_CSipCfgPeerReliable1xxRspHdr_Object = MibTableColumn
cSipCfgPeerReliable1xxRspHdr = _CSipCfgPeerReliable1xxRspHdr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 4),
    _CSipCfgPeerReliable1xxRspHdr_Type()
)
cSipCfgPeerReliable1xxRspHdr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerReliable1xxRspHdr.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerReliable1xxRspHdr.setDescription("This object specifies behavior with respect to Support or Require headers in SIP messages sent and received via this dial-peer. If the originating gateway is configured for 'require', the Require header is added to the outgoing INVITEs with the value of cSipCfgPeerReliable1xxStr. This requires the use of reliable provisional responses by the terminating gateway. Sessions will be torn down if this use cannot be supported by that gateway. If the originating gateway is configured for 'supported', the Supported header is added to the outgoing INVITEs with the value of cSipCfgPeerReliable1xxStr. This requires that an attempt to use reliable provisional responses be made, but sessions can continue without them. If the originating gateway is configured for 'disabled', the value of cSipCfgReliable1xxStr will NOT be added to either the Require or Supported headers of outgoing INVITEs. The value 'system' is the default and indicates that this dial-peer should use the value of cSipCfgReliable1xxRspHdr instead.")


class _CSipCfgPeerUrlType_Type(Integer32):
    """Custom type cSipCfgPeerUrlType based on Integer32"""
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
        *(("system", 1),
          ("sip", 2),
          ("tel", 3),
          ("sips", 4))
    )


_CSipCfgPeerUrlType_Type.__name__ = "Integer32"
_CSipCfgPeerUrlType_Object = MibTableColumn
cSipCfgPeerUrlType = _CSipCfgPeerUrlType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 5),
    _CSipCfgPeerUrlType_Type()
)
cSipCfgPeerUrlType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerUrlType.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerUrlType.setDescription("This object specifies the URL type sent in outbound INVITES generated by this device. The value 'system' is the default and indicates that this dial-peer should use the value of cSipCfgUrlType instead.")


class _CSipCfgPeerSwitchTransEnabled_Type(TruthValue):
    """Custom type cSipCfgPeerSwitchTransEnabled based on TruthValue"""
    defaultValue = 2


_CSipCfgPeerSwitchTransEnabled_Type.__name__ = "TruthValue"
_CSipCfgPeerSwitchTransEnabled_Object = MibTableColumn
cSipCfgPeerSwitchTransEnabled = _CSipCfgPeerSwitchTransEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 6),
    _CSipCfgPeerSwitchTransEnabled_Type()
)
cSipCfgPeerSwitchTransEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerSwitchTransEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerSwitchTransEnabled.setDescription("This object specifies if the functionality of switching between transports from UDP to TCP if the message size of a Request is greater than 1300 bytes is enabled or not.")


class _CSipCfgPeerAssertedID_Type(Integer32):
    """Custom type cSipCfgPeerAssertedID based on Integer32"""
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
        *(("pai", 1),
          ("ppi", 2),
          ("system", 3))
    )


_CSipCfgPeerAssertedID_Type.__name__ = "Integer32"
_CSipCfgPeerAssertedID_Object = MibTableColumn
cSipCfgPeerAssertedID = _CSipCfgPeerAssertedID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 7),
    _CSipCfgPeerAssertedID_Type()
)
cSipCfgPeerAssertedID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerAssertedID.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerAssertedID.setDescription("This object specifies the the type of asserted id enabled on the gateway at the dial peer level.")


class _CSipCfgPeerPrivacy_Type(Bits):
    """Custom type cSipCfgPeerPrivacy based on Bits"""
    namedValues = NamedValues(
        *(("header", 1),
          ("session", 2),
          ("user", 3),
          ("id", 4),
          ("pstn", 5),
          ("critical", 6),
          ("disable", 7),
          ("system", 8))
    )

_CSipCfgPeerPrivacy_Type.__name__ = "Bits"
_CSipCfgPeerPrivacy_Object = MibTableColumn
cSipCfgPeerPrivacy = _CSipCfgPeerPrivacy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 8),
    _CSipCfgPeerPrivacy_Type()
)
cSipCfgPeerPrivacy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerPrivacy.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerPrivacy.setDescription("This object specifies the the type of privacy enabled on the gateway at the dial peer level")


class _CSipCfgPeerAsymmetricPayload_Type(Integer32):
    """Custom type cSipCfgPeerAsymmetricPayload based on Integer32"""
    defaultValue = 4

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
        *(("dynamiccodec", 1),
          ("dtmf", 2),
          ("all", 3),
          ("system", 4))
    )


_CSipCfgPeerAsymmetricPayload_Type.__name__ = "Integer32"
_CSipCfgPeerAsymmetricPayload_Object = MibTableColumn
cSipCfgPeerAsymmetricPayload = _CSipCfgPeerAsymmetricPayload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 9),
    _CSipCfgPeerAsymmetricPayload_Type()
)
cSipCfgPeerAsymmetricPayload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerAsymmetricPayload.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerAsymmetricPayload.setDescription("This object specifies the the type of asymmetric payload support enabled on the gateway at the dial peer level")
_CSipCfgPeerLocalHost_Type = SnmpAdminString
_CSipCfgPeerLocalHost_Object = MibTableColumn
cSipCfgPeerLocalHost = _CSipCfgPeerLocalHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 10),
    _CSipCfgPeerLocalHost_Type()
)
cSipCfgPeerLocalHost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerLocalHost.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerLocalHost.setDescription("This object specifies dns of the local host dns:pots.cisco.com The session target is the IP host with dns name pots.cisco.com. The valid Mapping type definitions for the peer follow: dns - Syntax: dns:host.domain.")


class _CSipCfgPeerResourcePriorityMode_Type(Integer32):
    """Custom type cSipCfgPeerResourcePriorityMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("loose", 1),
          ("strict", 2))
    )


_CSipCfgPeerResourcePriorityMode_Type.__name__ = "Integer32"
_CSipCfgPeerResourcePriorityMode_Object = MibTableColumn
cSipCfgPeerResourcePriorityMode = _CSipCfgPeerResourcePriorityMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 11),
    _CSipCfgPeerResourcePriorityMode_Type()
)
cSipCfgPeerResourcePriorityMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerResourcePriorityMode.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerResourcePriorityMode.setDescription("The mode for resource priority header")


class _CSipCfgPeerResourcePriorityName_Type(Integer32):
    """Custom type cSipCfgPeerResourcePriorityName based on Integer32"""
    defaultValue = 4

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
        *(("drsn", 1),
          ("dsn", 2),
          ("q735", 3),
          ("none", 4))
    )


_CSipCfgPeerResourcePriorityName_Type.__name__ = "Integer32"
_CSipCfgPeerResourcePriorityName_Object = MibTableColumn
cSipCfgPeerResourcePriorityName = _CSipCfgPeerResourcePriorityName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 12),
    _CSipCfgPeerResourcePriorityName_Type()
)
cSipCfgPeerResourcePriorityName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerResourcePriorityName.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerResourcePriorityName.setDescription("The namespace for resource prioroty header")


class _CSipCfgPeerE911_Type(TruthValue):
    """Custom type cSipCfgPeerE911 based on TruthValue"""
    defaultValue = 2


_CSipCfgPeerE911_Type.__name__ = "TruthValue"
_CSipCfgPeerE911_Object = MibTableColumn
cSipCfgPeerE911 = _CSipCfgPeerE911_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 13),
    _CSipCfgPeerE911_Type()
)
cSipCfgPeerE911.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerE911.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerE911.setDescription("This object specifies e911 support for SIP This configuration is at the voip dial-peer voice-class sip level.")


class _CSipCfgPeerOptionsPingType_Type(Integer32):
    """Custom type cSipCfgPeerOptionsPingType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("system", 2))
    )


_CSipCfgPeerOptionsPingType_Type.__name__ = "Integer32"
_CSipCfgPeerOptionsPingType_Object = MibTableColumn
cSipCfgPeerOptionsPingType = _CSipCfgPeerOptionsPingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 14),
    _CSipCfgPeerOptionsPingType_Type()
)
cSipCfgPeerOptionsPingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerOptionsPingType.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerOptionsPingType.setDescription("This object specifies the amount of time to wait for gateway to ping the remote end with Options method")


class _CSipCfgPeerOptionsPingInt_Type(Integer32):
    """Custom type cSipCfgPeerOptionsPingInt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 1200),
    )


_CSipCfgPeerOptionsPingInt_Type.__name__ = "Integer32"
_CSipCfgPeerOptionsPingInt_Object = MibTableColumn
cSipCfgPeerOptionsPingInt = _CSipCfgPeerOptionsPingInt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 15),
    _CSipCfgPeerOptionsPingInt_Type()
)
cSipCfgPeerOptionsPingInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerOptionsPingInt.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerOptionsPingInt.setDescription("The Options Ping time interval.")


class _CSipCfgPeerClidStrip_Type(TruthValue):
    """Custom type cSipCfgPeerClidStrip based on TruthValue"""
    defaultValue = 2


_CSipCfgPeerClidStrip_Type.__name__ = "TruthValue"
_CSipCfgPeerClidStrip_Object = MibTableColumn
cSipCfgPeerClidStrip = _CSipCfgPeerClidStrip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 16),
    _CSipCfgPeerClidStrip_Type()
)
cSipCfgPeerClidStrip.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerClidStrip.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerClidStrip.setDescription("This object specifies clid strip info for SIP This configuration is at the voip dial-peer voice-class sip level.")


class _CSipCfgPeerClidNetpr_Type(TruthValue):
    """Custom type cSipCfgPeerClidNetpr based on TruthValue"""
    defaultValue = 2


_CSipCfgPeerClidNetpr_Type.__name__ = "TruthValue"
_CSipCfgPeerClidNetpr_Object = MibTableColumn
cSipCfgPeerClidNetpr = _CSipCfgPeerClidNetpr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 17),
    _CSipCfgPeerClidNetpr_Type()
)
cSipCfgPeerClidNetpr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerClidNetpr.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerClidNetpr.setDescription("This object specifies network provided info for SIP This configuration is at the voip dial-peer voice-class sip level.")


class _CSipCfgPeerClidSubName_Type(TruthValue):
    """Custom type cSipCfgPeerClidSubName based on TruthValue"""
    defaultValue = 2


_CSipCfgPeerClidSubName_Type.__name__ = "TruthValue"
_CSipCfgPeerClidSubName_Object = MibTableColumn
cSipCfgPeerClidSubName = _CSipCfgPeerClidSubName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 1, 1, 18),
    _CSipCfgPeerClidSubName_Type()
)
cSipCfgPeerClidSubName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPeerClidSubName.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPeerClidSubName.setDescription("This object specifies clid sub name info for SIP This configuration is at the voip dial-peer voice-class sip level.")


class _CSipCfgOutSessionTransport_Type(Integer32):
    """Custom type cSipCfgOutSessionTransport based on Integer32"""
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
        *(("udp", 1),
          ("tcp", 2),
          ("tls", 3))
    )


_CSipCfgOutSessionTransport_Type.__name__ = "Integer32"
_CSipCfgOutSessionTransport_Object = MibScalar
cSipCfgOutSessionTransport = _CSipCfgOutSessionTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 2),
    _CSipCfgOutSessionTransport_Type()
)
cSipCfgOutSessionTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgOutSessionTransport.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgOutSessionTransport.setDescription("This object specifies the session transport protocol that will be used for outbound SIP messages. This configuration is applicable to all dial-peers in the system having cSipCfgPeerOutSessionTransport set to 'system'.")


class _CSipCfgReliable1xxRspStr_Type(SnmpAdminString):
    """Custom type cSipCfgReliable1xxRspStr based on SnmpAdminString"""
    defaultValue = OctetString("100rel")


_CSipCfgReliable1xxRspStr_Type.__name__ = "SnmpAdminString"
_CSipCfgReliable1xxRspStr_Object = MibScalar
cSipCfgReliable1xxRspStr = _CSipCfgReliable1xxRspStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 3),
    _CSipCfgReliable1xxRspStr_Type()
)
cSipCfgReliable1xxRspStr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgReliable1xxRspStr.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgReliable1xxRspStr.setDescription("This object specifies the string that will be placed in either the Supported or Require SIP header, as specified by cSipCfgReliable1xxRspHdr.")


class _CSipCfgReliable1xxRspHdr_Type(Integer32):
    """Custom type cSipCfgReliable1xxRspHdr based on Integer32"""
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
        *(("supported", 1),
          ("require", 2),
          ("disabled", 3))
    )


_CSipCfgReliable1xxRspHdr_Type.__name__ = "Integer32"
_CSipCfgReliable1xxRspHdr_Object = MibScalar
cSipCfgReliable1xxRspHdr = _CSipCfgReliable1xxRspHdr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 4),
    _CSipCfgReliable1xxRspHdr_Type()
)
cSipCfgReliable1xxRspHdr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgReliable1xxRspHdr.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgReliable1xxRspHdr.setDescription("This object specifies behavior with respect to Supported or Require headers in SIP messages sent and received via this dial-peer. If the originating gateway is configured for 'require', the Require header is added to the outgoing INVITEs with the value of cSipCfgReliable1xxStr. This requires the use of reliable provisional responses by the terminating gateway. Sessions will be torn down if this use cannot be supported by that gateway. If the originating gateway is configured for 'supported', the Supported header is added to the outgoing INVITEs with the value of cSipCfgReliable1xxStr. This requires that an attempt to use reliable provisional responses be made, but sessions can continue without them. If the originating gateway is configured for 'disabled', the value of cSipCfgReliable1xxStr will NOT be added to either the Require or Supported headers of outgoing INVITEs.")


class _CSipCfgUrlType_Type(Integer32):
    """Custom type cSipCfgUrlType based on Integer32"""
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
        *(("sip", 1),
          ("tel", 2),
          ("sips", 3))
    )


_CSipCfgUrlType_Type.__name__ = "Integer32"
_CSipCfgUrlType_Object = MibScalar
cSipCfgUrlType = _CSipCfgUrlType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 5),
    _CSipCfgUrlType_Type()
)
cSipCfgUrlType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgUrlType.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgUrlType.setDescription("This object specifies the URL type sent in outbound INVITES generated by this device.")


class _CSipCfgAssertedID_Type(Integer32):
    """Custom type cSipCfgAssertedID based on Integer32"""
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
        *(("pai", 1),
          ("ppi", 2),
          ("disable", 3))
    )


_CSipCfgAssertedID_Type.__name__ = "Integer32"
_CSipCfgAssertedID_Object = MibScalar
cSipCfgAssertedID = _CSipCfgAssertedID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 6),
    _CSipCfgAssertedID_Type()
)
cSipCfgAssertedID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgAssertedID.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgAssertedID.setDescription("This object specifies the the type of asserted id enabled on the gateway at the global level")


class _CSipCfgPrivacy_Type(Bits):
    """Custom type cSipCfgPrivacy based on Bits"""
    namedValues = NamedValues(
        *(("header", 1),
          ("session", 2),
          ("user", 3),
          ("id", 4),
          ("pstn", 5),
          ("critical", 6),
          ("disable", 7))
    )

_CSipCfgPrivacy_Type.__name__ = "Bits"
_CSipCfgPrivacy_Object = MibScalar
cSipCfgPrivacy = _CSipCfgPrivacy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 7),
    _CSipCfgPrivacy_Type()
)
cSipCfgPrivacy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPrivacy.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPrivacy.setDescription("This object specifies the the type of asserted id enabled on the gateway at the global level")


class _CSipCfgAsymmetricPayload_Type(Integer32):
    """Custom type cSipCfgAsymmetricPayload based on Integer32"""
    defaultValue = 4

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
        *(("dynamiccodec", 1),
          ("dtmf", 2),
          ("all", 3),
          ("disable", 4))
    )


_CSipCfgAsymmetricPayload_Type.__name__ = "Integer32"
_CSipCfgAsymmetricPayload_Object = MibScalar
cSipCfgAsymmetricPayload = _CSipCfgAsymmetricPayload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 8),
    _CSipCfgAsymmetricPayload_Type()
)
cSipCfgAsymmetricPayload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgAsymmetricPayload.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgAsymmetricPayload.setDescription("This object specifies the the type of asymmetric payload support enabled on the gateway at the dial peer level")
_CSipCfgLocalHost_Type = SnmpAdminString
_CSipCfgLocalHost_Object = MibScalar
cSipCfgLocalHost = _CSipCfgLocalHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 9),
    _CSipCfgLocalHost_Type()
)
cSipCfgLocalHost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgLocalHost.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgLocalHost.setDescription("This object specifies dns of the local host dns:pots.cisco.com The session target is the IP host with dns name pots.cisco.com. The valid Mapping type definitions for the peer follow: dns - Syntax: dns:host.domain.")


class _CSipCfgE911_Type(TruthValue):
    """Custom type cSipCfgE911 based on TruthValue"""
    defaultValue = 2


_CSipCfgE911_Type.__name__ = "TruthValue"
_CSipCfgE911_Object = MibScalar
cSipCfgE911 = _CSipCfgE911_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 10),
    _CSipCfgE911_Type()
)
cSipCfgE911.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgE911.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgE911.setDescription("This object specifies e911 support for SIP This configuration is at the global level, and will only be considered if there exists no voip dial-peer.")


class _CSipCfgOptionsPingInt_Type(Integer32):
    """Custom type cSipCfgOptionsPingInt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 1200),
    )


_CSipCfgOptionsPingInt_Type.__name__ = "Integer32"
_CSipCfgOptionsPingInt_Object = MibScalar
cSipCfgOptionsPingInt = _CSipCfgOptionsPingInt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 11),
    _CSipCfgOptionsPingInt_Type()
)
cSipCfgOptionsPingInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgOptionsPingInt.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgOptionsPingInt.setDescription("The Options Ping time interval.")


class _CSipCfgClidStrip_Type(TruthValue):
    """Custom type cSipCfgClidStrip based on TruthValue"""
    defaultValue = 2


_CSipCfgClidStrip_Type.__name__ = "TruthValue"
_CSipCfgClidStrip_Object = MibScalar
cSipCfgClidStrip = _CSipCfgClidStrip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 12),
    _CSipCfgClidStrip_Type()
)
cSipCfgClidStrip.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgClidStrip.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgClidStrip.setDescription("This object specifies clid strip info for SIP This configuration is at the voip dial- voice-class sip level.")


class _CSipCfgClidNetpr_Type(TruthValue):
    """Custom type cSipCfgClidNetpr based on TruthValue"""
    defaultValue = 2


_CSipCfgClidNetpr_Type.__name__ = "TruthValue"
_CSipCfgClidNetpr_Object = MibScalar
cSipCfgClidNetpr = _CSipCfgClidNetpr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 13),
    _CSipCfgClidNetpr_Type()
)
cSipCfgClidNetpr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgClidNetpr.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgClidNetpr.setDescription("This object specifies network provided info for SIP This configuration is at the voip dial- voice-class sip level.")


class _CSipCfgClidSubName_Type(TruthValue):
    """Custom type cSipCfgClidSubName based on TruthValue"""
    defaultValue = 2


_CSipCfgClidSubName_Type.__name__ = "TruthValue"
_CSipCfgClidSubName_Object = MibScalar
cSipCfgClidSubName = _CSipCfgClidSubName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 4, 14),
    _CSipCfgClidSubName_Type()
)
cSipCfgClidSubName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgClidSubName.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgClidSubName.setDescription("This object specifies clid sub name info for SIP This configuration is at the voip dial- voice-class sip level.")
_CSipCfgStatusCauseMap_ObjectIdentity = ObjectIdentity
cSipCfgStatusCauseMap = _CSipCfgStatusCauseMap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5)
)
_CSipCfgStatusCauseTable_Object = MibTable
cSipCfgStatusCauseTable = _CSipCfgStatusCauseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cSipCfgStatusCauseTable.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgStatusCauseTable.setDescription("This table contains SIP status code to PSTN cause code mapping configuration. Inbound SIP response messages that will result in outbound PSTN signalling messages will have the SIP status codes transposed into the PSTN cause codes as prescribed by the contents of this table.")
_CSipCfgStatusCauseEntry_Object = MibTableRow
cSipCfgStatusCauseEntry = _CSipCfgStatusCauseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 1, 1)
)
cSipCfgStatusCauseEntry.setIndexNames(
    (0, "CISCO-SIP-UA-MIB", "cSipCfgStatusCodeIndex"),
)
if mibBuilder.loadTexts:
    cSipCfgStatusCauseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgStatusCauseEntry.setDescription("A row in the cSipCfgStatusCauseTable. Entries cannot be created or destroyed by the actions of any NMS.")
_CSipCfgStatusCodeIndex_Type = CSipStatusCode
_CSipCfgStatusCodeIndex_Object = MibTableColumn
cSipCfgStatusCodeIndex = _CSipCfgStatusCodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 1, 1, 1),
    _CSipCfgStatusCodeIndex_Type()
)
cSipCfgStatusCodeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSipCfgStatusCodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgStatusCodeIndex.setDescription("A unique identifier of a row in this table and a valid SIP status code.")


class _CSipCfgPstnCause_Type(Integer32):
    """Custom type cSipCfgPstnCause based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CSipCfgPstnCause_Type.__name__ = "Integer32"
_CSipCfgPstnCause_Object = MibTableColumn
cSipCfgPstnCause = _CSipCfgPstnCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 1, 1, 2),
    _CSipCfgPstnCause_Type()
)
cSipCfgPstnCause.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgPstnCause.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPstnCause.setDescription("The PSTN cause code to which the SIP status code given by cSipCfgStatusCodeIndex is to be mapped for outbound PSTN signalling messages.")
_CSipCfgStatusCauseStoreStatus_Type = StorageType
_CSipCfgStatusCauseStoreStatus_Object = MibTableColumn
cSipCfgStatusCauseStoreStatus = _CSipCfgStatusCauseStoreStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 1, 1, 3),
    _CSipCfgStatusCauseStoreStatus_Type()
)
cSipCfgStatusCauseStoreStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipCfgStatusCauseStoreStatus.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgStatusCauseStoreStatus.setDescription("This object reflects the storage status of this table entry. If the value is 'volatile', then this entry only exists in RAM and the information would be lost (reverting to defaults) on system reload. If the value is 'nonVolatile' then this entry has been written to NVRAM and will persist across system reloads.")
_CSipCfgCauseStatusTable_Object = MibTable
cSipCfgCauseStatusTable = _CSipCfgCauseStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cSipCfgCauseStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgCauseStatusTable.setDescription("This table contains PSTN cause code to SIP status code mapping configuration. Inbound PSTN signalling messages that will result in outbound SIP response messages will have the PSTN cause codes transposed into the SIP status codes as prescribed by the contents of this table.")
_CSipCfgCauseStatusEntry_Object = MibTableRow
cSipCfgCauseStatusEntry = _CSipCfgCauseStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 2, 1)
)
cSipCfgCauseStatusEntry.setIndexNames(
    (0, "CISCO-SIP-UA-MIB", "cSipCfgPstnCauseIndex"),
)
if mibBuilder.loadTexts:
    cSipCfgCauseStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgCauseStatusEntry.setDescription("A row in the cSipCfgCauseStatusTable. Entries cannot be created or destroyed by the actions of any NMS.")


class _CSipCfgPstnCauseIndex_Type(Integer32):
    """Custom type cSipCfgPstnCauseIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CSipCfgPstnCauseIndex_Type.__name__ = "Integer32"
_CSipCfgPstnCauseIndex_Object = MibTableColumn
cSipCfgPstnCauseIndex = _CSipCfgPstnCauseIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 2, 1, 1),
    _CSipCfgPstnCauseIndex_Type()
)
cSipCfgPstnCauseIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSipCfgPstnCauseIndex.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgPstnCauseIndex.setDescription("A unique identifier of a row in this table and a valid PSTN cause code.")
_CSipCfgStatusCode_Type = CSipStatusCode
_CSipCfgStatusCode_Object = MibTableColumn
cSipCfgStatusCode = _CSipCfgStatusCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 2, 1, 2),
    _CSipCfgStatusCode_Type()
)
cSipCfgStatusCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgStatusCode.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgStatusCode.setDescription("The SIP status code to which the PSTN cause code given by cSipCfgPstnCauseIndex is to be mapped for outbound SIP response messages.")
_CSipCfgCauseStatusStoreStatus_Type = StorageType
_CSipCfgCauseStatusStoreStatus_Object = MibTableColumn
cSipCfgCauseStatusStoreStatus = _CSipCfgCauseStatusStoreStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 5, 2, 1, 3),
    _CSipCfgCauseStatusStoreStatus_Type()
)
cSipCfgCauseStatusStoreStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipCfgCauseStatusStoreStatus.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgCauseStatusStoreStatus.setDescription("This object reflects the storage status of this table entry. If the value is 'volatile', then this entry only exists in RAM and the information would be lost (reverting to defaults) on system reload. If the value is 'nonVolatile' then this entry has been written to NVRAM and will persist across system reloads.")
_CSipCfgAaa_ObjectIdentity = ObjectIdentity
cSipCfgAaa = _CSipCfgAaa_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 6)
)


class _CSipCfgAaaUsername_Type(Integer32):
    """Custom type cSipCfgAaaUsername based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("callingNumber", 1),
          ("proxyAuth", 2))
    )


_CSipCfgAaaUsername_Type.__name__ = "Integer32"
_CSipCfgAaaUsername_Object = MibScalar
cSipCfgAaaUsername = _CSipCfgAaaUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 6, 1),
    _CSipCfgAaaUsername_Type()
)
cSipCfgAaaUsername.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgAaaUsername.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgAaaUsername.setDescription("This object specifies the source of the information used to populate the username attribute of AAA billing records.")
_CSipCfgVoiceServiceVoip_ObjectIdentity = ObjectIdentity
cSipCfgVoiceServiceVoip = _CSipCfgVoiceServiceVoip_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 7)
)


class _CSipCfgHeaderPassingEnabled_Type(TruthValue):
    """Custom type cSipCfgHeaderPassingEnabled based on TruthValue"""
    defaultValue = 2


_CSipCfgHeaderPassingEnabled_Type.__name__ = "TruthValue"
_CSipCfgHeaderPassingEnabled_Object = MibScalar
cSipCfgHeaderPassingEnabled = _CSipCfgHeaderPassingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 7, 1),
    _CSipCfgHeaderPassingEnabled_Type()
)
cSipCfgHeaderPassingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgHeaderPassingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgHeaderPassingEnabled.setDescription("This object specifies if support for passing SIP headers from Invite, Subscribe, Notify Request to the application is enabled. If 'true', the headers received in a message will be passed to the application. If 'false', the headers received in a message will not be passed to the application.")


class _CSipCfgMaxSubscriptionAccept_Type(Unsigned32):
    """Custom type cSipCfgMaxSubscriptionAccept based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CSipCfgMaxSubscriptionAccept_Type.__name__ = "Unsigned32"
_CSipCfgMaxSubscriptionAccept_Object = MibScalar
cSipCfgMaxSubscriptionAccept = _CSipCfgMaxSubscriptionAccept_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 7, 2),
    _CSipCfgMaxSubscriptionAccept_Type()
)
cSipCfgMaxSubscriptionAccept.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgMaxSubscriptionAccept.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgMaxSubscriptionAccept.setDescription("This object specifies the maximum number of concurrent SIP subscriptions a SIP Gateway can accept.")


class _CSipCfgMaxSubscriptionOriginate_Type(Unsigned32):
    """Custom type cSipCfgMaxSubscriptionOriginate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CSipCfgMaxSubscriptionOriginate_Type.__name__ = "Unsigned32"
_CSipCfgMaxSubscriptionOriginate_Object = MibScalar
cSipCfgMaxSubscriptionOriginate = _CSipCfgMaxSubscriptionOriginate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 7, 3),
    _CSipCfgMaxSubscriptionOriginate_Type()
)
cSipCfgMaxSubscriptionOriginate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgMaxSubscriptionOriginate.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgMaxSubscriptionOriginate.setDescription("This object specifies the maximum number of concurrent SIP subscriptions that a SIP Gateway can originate. Default is Max Dialpeers on platform. Maximum is 2*Max Dialpeers on Platform.")


class _CSipCfgSwitchTransportEnabled_Type(TruthValue):
    """Custom type cSipCfgSwitchTransportEnabled based on TruthValue"""
    defaultValue = 2


_CSipCfgSwitchTransportEnabled_Type.__name__ = "TruthValue"
_CSipCfgSwitchTransportEnabled_Object = MibScalar
cSipCfgSwitchTransportEnabled = _CSipCfgSwitchTransportEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 1, 7, 4),
    _CSipCfgSwitchTransportEnabled_Type()
)
cSipCfgSwitchTransportEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSipCfgSwitchTransportEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSipCfgSwitchTransportEnabled.setDescription("This object specifies if the functionality of switching between transports from udp to tcp if the message size of a Request is greater than 1300 bytes is enabled or not. This configuration is at the global level, and will only be considered if there exists no voip dial-peer.")
_CSipStats_ObjectIdentity = ObjectIdentity
cSipStats = _CSipStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2)
)
_CSipStatsInfo_ObjectIdentity = ObjectIdentity
cSipStatsInfo = _CSipStatsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1)
)
_CSipStatsInfoTryingIns_Type = Counter32
_CSipStatsInfoTryingIns_Object = MibScalar
cSipStatsInfoTryingIns = _CSipStatsInfoTryingIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 1),
    _CSipStatsInfoTryingIns_Type()
)
cSipStatsInfoTryingIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoTryingIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoTryingIns.setReference("RFC 2543, Sections 5.1.1 & 7.1.1")
if mibBuilder.loadTexts:
    cSipStatsInfoTryingIns.setDescription("This object reflects the total number of Trying (100) responses received by the user agent since system startup. Trying responses indicate that some unspecified action is being taken on behalf of this call, but the user has not yet been located. Inbound Trying responses indicate that outbound INVITE request sent out by this system have been received and are processed.")
_CSipStatsInfoTryingOuts_Type = Counter32
_CSipStatsInfoTryingOuts_Object = MibScalar
cSipStatsInfoTryingOuts = _CSipStatsInfoTryingOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 2),
    _CSipStatsInfoTryingOuts_Type()
)
cSipStatsInfoTryingOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoTryingOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoTryingOuts.setReference("RFC 2543, Sections 5.1.1 & 7.1.1")
if mibBuilder.loadTexts:
    cSipStatsInfoTryingOuts.setDescription("This object reflects the total number of Trying (100) responses sent by the user agent since system startup. Trying responses indicate that some unspecified action is being taken on behalf of this call, but the user has not yet been located. Outbound Trying responses indicate this system is successfully receiving INVITE requests and processing them on behalf of the system initiating the INVITE.")
_CSipStatsInfoRingingIns_Type = Counter32
_CSipStatsInfoRingingIns_Object = MibScalar
cSipStatsInfoRingingIns = _CSipStatsInfoRingingIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 3),
    _CSipStatsInfoRingingIns_Type()
)
cSipStatsInfoRingingIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoRingingIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoRingingIns.setReference("RFC 2543, Sections 5.1.1 & 7.1.2")
if mibBuilder.loadTexts:
    cSipStatsInfoRingingIns.setDescription("This object reflects the total number of Ringing (180) responses received by the user agent since system startup. A inbound Ringing response indicates that the UAS processing a INVITE initiated by this system has found a possible location where the desired end user has registered recently and is trying to alert the user.")
_CSipStatsInfoRingingOuts_Type = Counter32
_CSipStatsInfoRingingOuts_Object = MibScalar
cSipStatsInfoRingingOuts = _CSipStatsInfoRingingOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 4),
    _CSipStatsInfoRingingOuts_Type()
)
cSipStatsInfoRingingOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoRingingOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoRingingOuts.setReference("RFC 2543, Sections 5.1.1 & 7.1.2")
if mibBuilder.loadTexts:
    cSipStatsInfoRingingOuts.setDescription("This object reflects the total number of Ringing (180) responses sent by the user agent since system startup. A outbound Ringing response indicates that this system has processed an INVITE for a particular end user and found a possible location where that user has registered recently. The system is trying to alert the end user and is conveying that status to the system that originated the INVITE.")
_CSipStatsInfoForwardedIns_Type = Counter32
_CSipStatsInfoForwardedIns_Object = MibScalar
cSipStatsInfoForwardedIns = _CSipStatsInfoForwardedIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 5),
    _CSipStatsInfoForwardedIns_Type()
)
cSipStatsInfoForwardedIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoForwardedIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoForwardedIns.setReference("RFC 2543, Sections 5.1.1 & 7.1.3")
if mibBuilder.loadTexts:
    cSipStatsInfoForwardedIns.setDescription("This object reflects the total number of Call Is Being Forwarded (181) responses received by the user agent since system startup. A proxy server may use a Forwarded status code to indicate that the call is being forwarded to a different set of destinations. Inbound Forwarded responses indicate to this system that forwarding actions are taking place with regard to calls initiated by this system.")
_CSipStatsInfoForwardedOuts_Type = Counter32
_CSipStatsInfoForwardedOuts_Object = MibScalar
cSipStatsInfoForwardedOuts = _CSipStatsInfoForwardedOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 6),
    _CSipStatsInfoForwardedOuts_Type()
)
cSipStatsInfoForwardedOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoForwardedOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoForwardedOuts.setReference("RFC 2543, Sections 5.1.1 & 7.1.3")
if mibBuilder.loadTexts:
    cSipStatsInfoForwardedOuts.setDescription("This object reflects the total number of Call Is Being Forwarded (181) responses sent by the user agent since system startup. A proxy server may use a Forwarded status code to indicate that the call is being forwarded to a different set of destinations. Outbound Forwarded responses indicate this system is taking some forwarding action for calls and conveying that status to the system that initiated the calls.")
_CSipStatsInfoQueuedIns_Type = Counter32
_CSipStatsInfoQueuedIns_Object = MibScalar
cSipStatsInfoQueuedIns = _CSipStatsInfoQueuedIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 7),
    _CSipStatsInfoQueuedIns_Type()
)
cSipStatsInfoQueuedIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoQueuedIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoQueuedIns.setReference("RFC 2543, Sections 5.1.1 & 7.1.4")
if mibBuilder.loadTexts:
    cSipStatsInfoQueuedIns.setDescription("This object reflects the total number of Queued (182) responses received by the user agent since system startup. Inbound Queued responses indicate that the users this system is attempting to call are temporarily unavailable but the SIP agents operating on behalf of those users wish to queue the calls rather than reject them. When the called parties become available, this system can expect to receive the appropriate final status response. The Reason-Phrase from the Queued response messages Status-Line may give further details about the status of the call. Multiple Queued responses to update this system about the status of the queued call my be received.")
_CSipStatsInfoQueuedOuts_Type = Counter32
_CSipStatsInfoQueuedOuts_Object = MibScalar
cSipStatsInfoQueuedOuts = _CSipStatsInfoQueuedOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 8),
    _CSipStatsInfoQueuedOuts_Type()
)
cSipStatsInfoQueuedOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoQueuedOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoQueuedOuts.setReference("RFC 2543, Sections 5.1.1 & 7.1.4")
if mibBuilder.loadTexts:
    cSipStatsInfoQueuedOuts.setDescription("This object reflects the total number of Queued (182) responses sent by the user agent since system startup. Outbound Queued responses indicate this system has determined that the called party is temporarily unavailable but the call is not rejected. Rather the call is queued until the called party becomes available. Queued responses messages are sent to the system originating the call request to convey the current status of a queued call.")
_CSipStatsInfoSessionProgIns_Type = Counter32
_CSipStatsInfoSessionProgIns_Object = MibScalar
cSipStatsInfoSessionProgIns = _CSipStatsInfoSessionProgIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 9),
    _CSipStatsInfoSessionProgIns_Type()
)
cSipStatsInfoSessionProgIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoSessionProgIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoSessionProgIns.setDescription("This object reflects the total number of Session Progress (183) responses received by the user agent since system startup.")
_CSipStatsInfoSessionProgOuts_Type = Counter32
_CSipStatsInfoSessionProgOuts_Object = MibScalar
cSipStatsInfoSessionProgOuts = _CSipStatsInfoSessionProgOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 1, 10),
    _CSipStatsInfoSessionProgOuts_Type()
)
cSipStatsInfoSessionProgOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsInfoSessionProgOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsInfoSessionProgOuts.setDescription("This object reflects the total number of Session Progress (183) responses sent by the user agent since system startup.")
_CSipStatsSuccess_ObjectIdentity = ObjectIdentity
cSipStatsSuccess = _CSipStatsSuccess_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2)
)
_CSipStatsSuccessOkIns_Type = Counter32
_CSipStatsSuccessOkIns_Object = MibScalar
cSipStatsSuccessOkIns = _CSipStatsSuccessOkIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 1),
    _CSipStatsSuccessOkIns_Type()
)
cSipStatsSuccessOkIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkIns.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkIns.setReference("RFC 2543, Sections 5.1.1 & 7.2.1")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkIns.setDescription("This object reflects the total number of Ok (200) responses received by the user agent since system startup. The meaning of inbound Ok responses depends on the method used in the associated request. BYE : The Ok response means the call has been terminated. CANCEL : The Ok response means the search for the end user has been cancelled. INVITE : The Ok response means the called party has agreed to participate in the call. OPTIONS : The Ok response means the called party has agreed to share its capabilities. REGISTER : The Ok response means the registration has succeeded.")
_CSipStatsSuccessOkOuts_Type = Counter32
_CSipStatsSuccessOkOuts_Object = MibScalar
cSipStatsSuccessOkOuts = _CSipStatsSuccessOkOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 2),
    _CSipStatsSuccessOkOuts_Type()
)
cSipStatsSuccessOkOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkOuts.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkOuts.setReference("RFC 2543, Sections 5.1.1 & 7.2.1")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkOuts.setDescription("This object reflects the total number of Ok (200) responses sent by the user agent since system startup. The meaning of outbound Ok responses depends on the method used in the associated request. BYE : The Ok response means the call has been terminated. CANCEL : The Ok response means the search for the end user has been cancelled. INVITE : The Ok response means the called party has agreed to participate in the call. OPTIONS : The Ok response means the called party has agreed to share its capabilities. REGISTER : The Ok response means the registration has succeeded.")
_CSipStatsSuccessAcceptedIns_Type = Counter32
_CSipStatsSuccessAcceptedIns_Object = MibScalar
cSipStatsSuccessAcceptedIns = _CSipStatsSuccessAcceptedIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 3),
    _CSipStatsSuccessAcceptedIns_Type()
)
cSipStatsSuccessAcceptedIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsSuccessAcceptedIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsSuccessAcceptedIns.setReference("draft-ietf-sip-cc-transfer-04.txt")
if mibBuilder.loadTexts:
    cSipStatsSuccessAcceptedIns.setDescription("This object reflects the total number of Accepted (202) responses received by the user agent since system startup. The meaning of outbound 202 Ok responses depends on the method used in the associated request.")
_CSipStatsSuccessAcceptedOuts_Type = Counter32
_CSipStatsSuccessAcceptedOuts_Object = MibScalar
cSipStatsSuccessAcceptedOuts = _CSipStatsSuccessAcceptedOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 4),
    _CSipStatsSuccessAcceptedOuts_Type()
)
cSipStatsSuccessAcceptedOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsSuccessAcceptedOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsSuccessAcceptedOuts.setReference("draft-ietf-sip-cc-transfer-04.txt")
if mibBuilder.loadTexts:
    cSipStatsSuccessAcceptedOuts.setDescription("This object reflects the total number of Accepted (202) responses sent by the user agent since system startup. The meaning of outbound 202 Ok responses depends on the method used in the associated request.")
_CSipStatsSuccessOkTable_Object = MibTable
cSipStatsSuccessOkTable = _CSipStatsSuccessOkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 5)
)
if mibBuilder.loadTexts:
    cSipStatsSuccessOkTable.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkTable.setDescription("This table contains statistics for sent and received 200 Ok response messages. The statistics are kept on per SIP method basis.")
_CSipStatsSuccessOkEntry_Object = MibTableRow
cSipStatsSuccessOkEntry = _CSipStatsSuccessOkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 5, 1)
)
cSipStatsSuccessOkEntry.setIndexNames(
    (0, "CISCO-SIP-UA-MIB", "cSipStatsSuccessOkMethod"),
)
if mibBuilder.loadTexts:
    cSipStatsSuccessOkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkEntry.setDescription("A row in the cSipStatsSuccessOkTable. There is an entry for each SIP method for which 200 Ok inbound and/or outbound statistics are kept.")
_CSipStatsSuccessOkMethod_Type = CSipMethodStr
_CSipStatsSuccessOkMethod_Object = MibTableColumn
cSipStatsSuccessOkMethod = _CSipStatsSuccessOkMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 5, 1, 1),
    _CSipStatsSuccessOkMethod_Type()
)
cSipStatsSuccessOkMethod.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkMethod.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkMethod.setDescription("This object is used for instance identification of objects in this table. The value reflects a SIP method.")
_CSipStatsSuccessOkInbounds_Type = Counter32
_CSipStatsSuccessOkInbounds_Object = MibTableColumn
cSipStatsSuccessOkInbounds = _CSipStatsSuccessOkInbounds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 5, 1, 2),
    _CSipStatsSuccessOkInbounds_Type()
)
cSipStatsSuccessOkInbounds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkInbounds.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkInbounds.setDescription("This object reflects the total number of Ok (200) responses sent by the user agent, since system startup, that were associated with the SIP method as specified by cSipStatsSuccessOkMethod.")
_CSipStatsSuccessOkOutbounds_Type = Counter32
_CSipStatsSuccessOkOutbounds_Object = MibTableColumn
cSipStatsSuccessOkOutbounds = _CSipStatsSuccessOkOutbounds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 2, 5, 1, 3),
    _CSipStatsSuccessOkOutbounds_Type()
)
cSipStatsSuccessOkOutbounds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkOutbounds.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsSuccessOkOutbounds.setDescription("This object reflects the total number of Ok (200) responses received by the user agent, since system startup, that were associated with the SIP method as specified by cSipStatsSuccessOkMethod.")
_CSipStatsRedirect_ObjectIdentity = ObjectIdentity
cSipStatsRedirect = _CSipStatsRedirect_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3)
)
_CSipStatsRedirMultipleChoices_Type = Counter32
_CSipStatsRedirMultipleChoices_Object = MibScalar
cSipStatsRedirMultipleChoices = _CSipStatsRedirMultipleChoices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3, 1),
    _CSipStatsRedirMultipleChoices_Type()
)
cSipStatsRedirMultipleChoices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRedirMultipleChoices.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRedirMultipleChoices.setReference("RFC 2543, Section 5.1.1 & 7.3.1")
if mibBuilder.loadTexts:
    cSipStatsRedirMultipleChoices.setDescription("This object reflects the total number of Multiple Choices (300) responses received by the user agent since system startup. Multiple Choices responses indicate that the called party can be reached at several different locations and the server cannot or prefers not to proxy the request.")
_CSipStatsRedirMovedPerms_Type = Counter32
_CSipStatsRedirMovedPerms_Object = MibScalar
cSipStatsRedirMovedPerms = _CSipStatsRedirMovedPerms_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3, 2),
    _CSipStatsRedirMovedPerms_Type()
)
cSipStatsRedirMovedPerms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedPerms.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedPerms.setReference("RFC 2543, Sections 5.1.1 & 7.3.2")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedPerms.setDescription("This object reflects the total number of Moved Permanently (301) responses received by the user agent since system startup. Moved Permanently responses indicate that the called party can no longer be found at the address offered in the request and the requesting UAC should retry at the new address given by the Contact header field of the response.")
_CSipStatsRedirMovedTemps_Type = Counter32
_CSipStatsRedirMovedTemps_Object = MibScalar
cSipStatsRedirMovedTemps = _CSipStatsRedirMovedTemps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3, 3),
    _CSipStatsRedirMovedTemps_Type()
)
cSipStatsRedirMovedTemps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTemps.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTemps.setReference("RFC 2543, Sections 5.1.1 & 7.3.3")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTemps.setDescription("This object reflects the total number of Moved Temporarily (302) responses received by the user agent since system startup. Moved Temporarily responses indicate the UAC should retry the request directed at the new address(es) given by the Contact header field of the response. The duration of this redirection can be indicated through the Expires header. If no explicit expiration time is given, the new address(es) are only valid for this call.")
_CSipStatsRedirSeeOthers_Type = Counter32
_CSipStatsRedirSeeOthers_Object = MibScalar
cSipStatsRedirSeeOthers = _CSipStatsRedirSeeOthers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3, 4),
    _CSipStatsRedirSeeOthers_Type()
)
cSipStatsRedirSeeOthers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRedirSeeOthers.setStatus("obsolete")
if mibBuilder.loadTexts:
    cSipStatsRedirSeeOthers.setReference("RFC 2543, Sections 5.1.1")
if mibBuilder.loadTexts:
    cSipStatsRedirSeeOthers.setDescription("This object reflects the total number of See Other (303) responses received by the user agent since system startup.")
_CSipStatsRedirUseProxys_Type = Counter32
_CSipStatsRedirUseProxys_Object = MibScalar
cSipStatsRedirUseProxys = _CSipStatsRedirUseProxys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3, 5),
    _CSipStatsRedirUseProxys_Type()
)
cSipStatsRedirUseProxys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRedirUseProxys.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRedirUseProxys.setReference("RFC 2543, Sections 5.1.1 & 7.3.4")
if mibBuilder.loadTexts:
    cSipStatsRedirUseProxys.setDescription("This object reflects the total number of Use Proxy (305) responses received by the user agent since system startup. See Other responses indicate that requested resources must be accessed through the proxy given by the Contact header field of the response. The recipient of this response is expected to repeat this single request via the proxy.")
_CSipStatsRedirAltServices_Type = Counter32
_CSipStatsRedirAltServices_Object = MibScalar
cSipStatsRedirAltServices = _CSipStatsRedirAltServices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3, 6),
    _CSipStatsRedirAltServices_Type()
)
cSipStatsRedirAltServices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRedirAltServices.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRedirAltServices.setReference("RFC 2543, Sections 5.1.1 & 7.3.5")
if mibBuilder.loadTexts:
    cSipStatsRedirAltServices.setDescription("This object reflects the total number of Alternative Service (380) responses received by the user agent since system startup. Alternative Service responses indicate that the call was not successful, but alternative services are possible. Those alternative services are described in the message body of the response.")
_CSipStatsRedirMovedTempsIns_Type = Counter32
_CSipStatsRedirMovedTempsIns_Object = MibScalar
cSipStatsRedirMovedTempsIns = _CSipStatsRedirMovedTempsIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3, 7),
    _CSipStatsRedirMovedTempsIns_Type()
)
cSipStatsRedirMovedTempsIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTempsIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTempsIns.setReference("RFC 3261 Section 21.3.3")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTempsIns.setDescription("This object reflects the total number of Moved Temporarily (302) responses received by the user agent since system startup. Moved Temporarily responses indicate the UAC should retry the request directed at the new address(es) given by the Contact header field of the response. The duration of this redirection can be indicated through the Expires header. If no explicit expiration time is given, the new address(es) are only valid for this call.")
_CSipStatsRedirMovedTempsOuts_Type = Counter32
_CSipStatsRedirMovedTempsOuts_Object = MibScalar
cSipStatsRedirMovedTempsOuts = _CSipStatsRedirMovedTempsOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 3, 8),
    _CSipStatsRedirMovedTempsOuts_Type()
)
cSipStatsRedirMovedTempsOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTempsOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTempsOuts.setReference("RFC 3261, Section 21.3.3")
if mibBuilder.loadTexts:
    cSipStatsRedirMovedTempsOuts.setDescription("This object reflects the total number of Moved Temporarily (302) responses sent by the user agent since system startup.")
_CSipStatsErrClient_ObjectIdentity = ObjectIdentity
cSipStatsErrClient = _CSipStatsErrClient_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4)
)
_CSipStatsClientBadRequestIns_Type = Counter32
_CSipStatsClientBadRequestIns_Object = MibScalar
cSipStatsClientBadRequestIns = _CSipStatsClientBadRequestIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 1),
    _CSipStatsClientBadRequestIns_Type()
)
cSipStatsClientBadRequestIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientBadRequestIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientBadRequestIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.1")
if mibBuilder.loadTexts:
    cSipStatsClientBadRequestIns.setDescription("This object reflects the total number of Bad Request (400) responses received by the user agent since system startup. Inbound Bad Request responses indicate that requests issued by this system could not be understood due to malformed syntax.")
_CSipStatsClientBadRequestOuts_Type = Counter32
_CSipStatsClientBadRequestOuts_Object = MibScalar
cSipStatsClientBadRequestOuts = _CSipStatsClientBadRequestOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 2),
    _CSipStatsClientBadRequestOuts_Type()
)
cSipStatsClientBadRequestOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientBadRequestOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientBadRequestOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.1")
if mibBuilder.loadTexts:
    cSipStatsClientBadRequestOuts.setDescription("This object reflects the total number of Bad Request (400) responses sent by the user agent since system startup. Outbound Bad Request responses indicate that requests received by this system could not be understood due to malformed syntax.")
_CSipStatsClientUnauthorizedIns_Type = Counter32
_CSipStatsClientUnauthorizedIns_Object = MibScalar
cSipStatsClientUnauthorizedIns = _CSipStatsClientUnauthorizedIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 3),
    _CSipStatsClientUnauthorizedIns_Type()
)
cSipStatsClientUnauthorizedIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientUnauthorizedIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientUnauthorizedIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.2")
if mibBuilder.loadTexts:
    cSipStatsClientUnauthorizedIns.setDescription("This object reflects the total number of Unauthorized (401) responses received by the user agent since system startup. Inbound Unauthorized responses indicate that requests issued by this system require user authentication.")
_CSipStatsClientUnauthorizedOuts_Type = Counter32
_CSipStatsClientUnauthorizedOuts_Object = MibScalar
cSipStatsClientUnauthorizedOuts = _CSipStatsClientUnauthorizedOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 4),
    _CSipStatsClientUnauthorizedOuts_Type()
)
cSipStatsClientUnauthorizedOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientUnauthorizedOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientUnauthorizedOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.2")
if mibBuilder.loadTexts:
    cSipStatsClientUnauthorizedOuts.setDescription("This object reflects the total number of Unauthorized (401) responses sent by the user agent since system startup. Outbound Unauthorized responses indicate that requests received by this system require user authentication.")
_CSipStatsClientPaymentReqdIns_Type = Counter32
_CSipStatsClientPaymentReqdIns_Object = MibScalar
cSipStatsClientPaymentReqdIns = _CSipStatsClientPaymentReqdIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 5),
    _CSipStatsClientPaymentReqdIns_Type()
)
cSipStatsClientPaymentReqdIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientPaymentReqdIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientPaymentReqdIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.3")
if mibBuilder.loadTexts:
    cSipStatsClientPaymentReqdIns.setDescription("This object reflects the total number of Payment Required (402) responses received by the user agent since system startup.")
_CSipStatsClientPaymentReqdOuts_Type = Counter32
_CSipStatsClientPaymentReqdOuts_Object = MibScalar
cSipStatsClientPaymentReqdOuts = _CSipStatsClientPaymentReqdOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 6),
    _CSipStatsClientPaymentReqdOuts_Type()
)
cSipStatsClientPaymentReqdOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientPaymentReqdOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientPaymentReqdOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.3")
if mibBuilder.loadTexts:
    cSipStatsClientPaymentReqdOuts.setDescription("This object reflects the total number of Payment Required (402) responses sent by the user agent since system startup.")
_CSipStatsClientForbiddenIns_Type = Counter32
_CSipStatsClientForbiddenIns_Object = MibScalar
cSipStatsClientForbiddenIns = _CSipStatsClientForbiddenIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 7),
    _CSipStatsClientForbiddenIns_Type()
)
cSipStatsClientForbiddenIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientForbiddenIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientForbiddenIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.4")
if mibBuilder.loadTexts:
    cSipStatsClientForbiddenIns.setDescription("This object reflects the total number of Forbidden (403) responses received by the user agent since system startup. Inbound Forbidden responses indicate that requests issued by this system are understood by the server but the server refuses to fulfill the request. Authorization will not help and the requests should not be repeated.")
_CSipStatsClientForbiddenOuts_Type = Counter32
_CSipStatsClientForbiddenOuts_Object = MibScalar
cSipStatsClientForbiddenOuts = _CSipStatsClientForbiddenOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 8),
    _CSipStatsClientForbiddenOuts_Type()
)
cSipStatsClientForbiddenOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientForbiddenOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientForbiddenOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.4")
if mibBuilder.loadTexts:
    cSipStatsClientForbiddenOuts.setDescription("This object reflects the total number of Forbidden (403) responses sent by the user agent since system startup. Outbound Forbidden responses indicate that requests received by this system are understood but this system is refusing to fulfill the requests.")
_CSipStatsClientNotFoundIns_Type = Counter32
_CSipStatsClientNotFoundIns_Object = MibScalar
cSipStatsClientNotFoundIns = _CSipStatsClientNotFoundIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 9),
    _CSipStatsClientNotFoundIns_Type()
)
cSipStatsClientNotFoundIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientNotFoundIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientNotFoundIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.5")
if mibBuilder.loadTexts:
    cSipStatsClientNotFoundIns.setDescription("This object reflects the total number of Not Found (404) responses received by the user agent since system startup. Inbound Not Found responses indicate that the called party does not exist at the domain specified in the Request-URI or the domain is not handled by the recipient of the request.")
_CSipStatsClientNotFoundOuts_Type = Counter32
_CSipStatsClientNotFoundOuts_Object = MibScalar
cSipStatsClientNotFoundOuts = _CSipStatsClientNotFoundOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 10),
    _CSipStatsClientNotFoundOuts_Type()
)
cSipStatsClientNotFoundOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientNotFoundOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientNotFoundOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.5")
if mibBuilder.loadTexts:
    cSipStatsClientNotFoundOuts.setDescription("This object reflects the total number of Not Found (404) responses sent by the user agent since system startup. Outbound Not Found responses indicate that this system knows that the called party does not exist at the domain specified in the Request-URI or the domain is not handled by this system.")
_CSipStatsClientMethNotAllowedIns_Type = Counter32
_CSipStatsClientMethNotAllowedIns_Object = MibScalar
cSipStatsClientMethNotAllowedIns = _CSipStatsClientMethNotAllowedIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 11),
    _CSipStatsClientMethNotAllowedIns_Type()
)
cSipStatsClientMethNotAllowedIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientMethNotAllowedIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientMethNotAllowedIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.6")
if mibBuilder.loadTexts:
    cSipStatsClientMethNotAllowedIns.setDescription("This object reflects the total number of Method Not Allowed (405) received responses by the user agent. Inbound Method Not Allowed responses indicate that requests issued by this system have specified a SIP method in the Request-Line that is not allowed for the address identified by the Request-URI.")
_CSipStatsClientMethNotAllowedOuts_Type = Counter32
_CSipStatsClientMethNotAllowedOuts_Object = MibScalar
cSipStatsClientMethNotAllowedOuts = _CSipStatsClientMethNotAllowedOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 12),
    _CSipStatsClientMethNotAllowedOuts_Type()
)
cSipStatsClientMethNotAllowedOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientMethNotAllowedOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientMethNotAllowedOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.6")
if mibBuilder.loadTexts:
    cSipStatsClientMethNotAllowedOuts.setDescription("This object reflects the total number of Method Not Allowed (405) received sent by the user agent since system startup. Outbound Method Not Allowed responses indicate that requests received by this system have SIP methods specified in the Request-Line that are not allowed for the address identified by the Request-URI.")
_CSipStatsClientNotAcceptableIns_Type = Counter32
_CSipStatsClientNotAcceptableIns_Object = MibScalar
cSipStatsClientNotAcceptableIns = _CSipStatsClientNotAcceptableIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 13),
    _CSipStatsClientNotAcceptableIns_Type()
)
cSipStatsClientNotAcceptableIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientNotAcceptableIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientNotAcceptableIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.7")
if mibBuilder.loadTexts:
    cSipStatsClientNotAcceptableIns.setDescription("This object reflects the total number of Not Acceptable (406) responses received by the user agent since system startup. Inbound Not Acceptable responses indicate the resources identified by requests issued by this system cannot generate responses with content characteristics acceptable to this system according to the accept headers sent in the requests.")
_CSipStatsClientNotAcceptableOuts_Type = Counter32
_CSipStatsClientNotAcceptableOuts_Object = MibScalar
cSipStatsClientNotAcceptableOuts = _CSipStatsClientNotAcceptableOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 14),
    _CSipStatsClientNotAcceptableOuts_Type()
)
cSipStatsClientNotAcceptableOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientNotAcceptableOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientNotAcceptableOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.7")
if mibBuilder.loadTexts:
    cSipStatsClientNotAcceptableOuts.setDescription("This object reflects the total number of Not Acceptable (406) responses sent by the user agent since system startup. Outbound Not Acceptable responses indicate that the resources identified by requests received by this system cannot generate responses with content characteristics acceptable to the system sending the requests.")
_CSipStatsClientProxyAuthReqdIns_Type = Counter32
_CSipStatsClientProxyAuthReqdIns_Object = MibScalar
cSipStatsClientProxyAuthReqdIns = _CSipStatsClientProxyAuthReqdIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 15),
    _CSipStatsClientProxyAuthReqdIns_Type()
)
cSipStatsClientProxyAuthReqdIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientProxyAuthReqdIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientProxyAuthReqdIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.8")
if mibBuilder.loadTexts:
    cSipStatsClientProxyAuthReqdIns.setDescription("This object reflects the total number of Proxy Authentication Required (407) responses received by the user agent since system startup. Inbound Proxy Authentication Required responses indicate that this system must authenticate itself with the proxy before gaining access to the requested resource.")
_CSipStatsClientProxyAuthReqdOuts_Type = Counter32
_CSipStatsClientProxyAuthReqdOuts_Object = MibScalar
cSipStatsClientProxyAuthReqdOuts = _CSipStatsClientProxyAuthReqdOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 16),
    _CSipStatsClientProxyAuthReqdOuts_Type()
)
cSipStatsClientProxyAuthReqdOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientProxyAuthReqdOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientProxyAuthReqdOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.8")
if mibBuilder.loadTexts:
    cSipStatsClientProxyAuthReqdOuts.setDescription("This object reflects the total number of Proxy Authentication Required (407) responses sent by the user agent since system startup. Outbound Proxy Authentication Required responses indicate that the systems issuing requests being processed by this system must authenticate themselves with this system before gaining access to requested resources.")
_CSipStatsClientReqTimeoutIns_Type = Counter32
_CSipStatsClientReqTimeoutIns_Object = MibScalar
cSipStatsClientReqTimeoutIns = _CSipStatsClientReqTimeoutIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 17),
    _CSipStatsClientReqTimeoutIns_Type()
)
cSipStatsClientReqTimeoutIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqTimeoutIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqTimeoutIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.9")
if mibBuilder.loadTexts:
    cSipStatsClientReqTimeoutIns.setDescription("This object reflects the total number of Request Timeout (408) responses received by the user agent since system startup. Inbound Request Timeout responses indicate that requests issued by this system are not being processed by the server within the time indicated in the Expires header of the request.")
_CSipStatsClientReqTimeoutOuts_Type = Counter32
_CSipStatsClientReqTimeoutOuts_Object = MibScalar
cSipStatsClientReqTimeoutOuts = _CSipStatsClientReqTimeoutOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 18),
    _CSipStatsClientReqTimeoutOuts_Type()
)
cSipStatsClientReqTimeoutOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqTimeoutOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqTimeoutOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.9")
if mibBuilder.loadTexts:
    cSipStatsClientReqTimeoutOuts.setDescription("This object reflects the total number of Request Timeout (408) responses sent by the user agent since system startup. Outbound Request Timeout responses indicate that this system is not able to produce an appropriate response within the time indicated in the Expires header of the request.")
_CSipStatsClientConflictIns_Type = Counter32
_CSipStatsClientConflictIns_Object = MibScalar
cSipStatsClientConflictIns = _CSipStatsClientConflictIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 19),
    _CSipStatsClientConflictIns_Type()
)
cSipStatsClientConflictIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientConflictIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientConflictIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.10")
if mibBuilder.loadTexts:
    cSipStatsClientConflictIns.setDescription("This object reflects the total number of Conflict (409) responses received by the user agent since system startup. Inbound Conflict responses indicate that requests issued by this system could not be completed due to a conflict with the current state of a requested resource.")
_CSipStatsClientConflictOuts_Type = Counter32
_CSipStatsClientConflictOuts_Object = MibScalar
cSipStatsClientConflictOuts = _CSipStatsClientConflictOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 20),
    _CSipStatsClientConflictOuts_Type()
)
cSipStatsClientConflictOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientConflictOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientConflictOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.10")
if mibBuilder.loadTexts:
    cSipStatsClientConflictOuts.setDescription("This object reflects the total number of Conflict (409) responses sent by the user agent since system startup. Outbound Conflict responses indicate that requests received by this system could not be completed due to a conflict with the current state of a requested resource.")
_CSipStatsClientGoneIns_Type = Counter32
_CSipStatsClientGoneIns_Object = MibScalar
cSipStatsClientGoneIns = _CSipStatsClientGoneIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 21),
    _CSipStatsClientGoneIns_Type()
)
cSipStatsClientGoneIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientGoneIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientGoneIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.11")
if mibBuilder.loadTexts:
    cSipStatsClientGoneIns.setDescription("This object reflects the total number of Gone (410) responses received by the user agent since system startup. Inbound Gone responses indicate that resources requested by this system are no longer available at the recipient server and no forwarding address is known.")
_CSipStatsClientGoneOuts_Type = Counter32
_CSipStatsClientGoneOuts_Object = MibScalar
cSipStatsClientGoneOuts = _CSipStatsClientGoneOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 22),
    _CSipStatsClientGoneOuts_Type()
)
cSipStatsClientGoneOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientGoneOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientGoneOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.11")
if mibBuilder.loadTexts:
    cSipStatsClientGoneOuts.setDescription("This object reflects the total number of Gone (410) responses sent by the user agent since system startup. Outbound Gone responses indicate that the requested resources are no longer available at this system and no forwarding address is known.")
_CSipStatsClientLengthRequiredIns_Type = Counter32
_CSipStatsClientLengthRequiredIns_Object = MibScalar
cSipStatsClientLengthRequiredIns = _CSipStatsClientLengthRequiredIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 23),
    _CSipStatsClientLengthRequiredIns_Type()
)
cSipStatsClientLengthRequiredIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientLengthRequiredIns.setStatus("obsolete")
if mibBuilder.loadTexts:
    cSipStatsClientLengthRequiredIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.12")
if mibBuilder.loadTexts:
    cSipStatsClientLengthRequiredIns.setDescription("This object reflects the total number of Length Required (411) responses received by the user agent since system startup. Inbound Length Required responses indicate that requests issued by this system are being refused by servers because of no defined Content-Length header field.")
_CSipStatsClientLengthRequiredOuts_Type = Counter32
_CSipStatsClientLengthRequiredOuts_Object = MibScalar
cSipStatsClientLengthRequiredOuts = _CSipStatsClientLengthRequiredOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 24),
    _CSipStatsClientLengthRequiredOuts_Type()
)
cSipStatsClientLengthRequiredOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientLengthRequiredOuts.setStatus("obsolete")
if mibBuilder.loadTexts:
    cSipStatsClientLengthRequiredOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.12")
if mibBuilder.loadTexts:
    cSipStatsClientLengthRequiredOuts.setDescription("This object reflects the total number of Length Required (411) responses sent by the user agent since system startup. Outbound Length Required responses indicate that requests received by this system are being refused because of no defined Content-Length header field.")
_CSipStatsClientReqEntTooLargeIns_Type = Counter32
_CSipStatsClientReqEntTooLargeIns_Object = MibScalar
cSipStatsClientReqEntTooLargeIns = _CSipStatsClientReqEntTooLargeIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 25),
    _CSipStatsClientReqEntTooLargeIns_Type()
)
cSipStatsClientReqEntTooLargeIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqEntTooLargeIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqEntTooLargeIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.13")
if mibBuilder.loadTexts:
    cSipStatsClientReqEntTooLargeIns.setDescription("This object reflects the total number of Request Entity Too Large (413) responses received by the user agent since system startup. Inbound Request Entity Too Large responses indicate that requests issued by this system are being refused because the request is larger than the server is willing or able to process.")
_CSipStatsClientReqEntTooLargeOuts_Type = Counter32
_CSipStatsClientReqEntTooLargeOuts_Object = MibScalar
cSipStatsClientReqEntTooLargeOuts = _CSipStatsClientReqEntTooLargeOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 26),
    _CSipStatsClientReqEntTooLargeOuts_Type()
)
cSipStatsClientReqEntTooLargeOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqEntTooLargeOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqEntTooLargeOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.13")
if mibBuilder.loadTexts:
    cSipStatsClientReqEntTooLargeOuts.setDescription("This object reflects the total number of Request Entity Too Large (413) responses sent by the user agent since system startup. Outbound Request Entity Too Large responses indicate that requests received by this system are larger than this system is willing or able to process.")
_CSipStatsClientReqURITooLargeIns_Type = Counter32
_CSipStatsClientReqURITooLargeIns_Object = MibScalar
cSipStatsClientReqURITooLargeIns = _CSipStatsClientReqURITooLargeIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 27),
    _CSipStatsClientReqURITooLargeIns_Type()
)
cSipStatsClientReqURITooLargeIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqURITooLargeIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqURITooLargeIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.14")
if mibBuilder.loadTexts:
    cSipStatsClientReqURITooLargeIns.setDescription("This object reflects the total number of Request-URI Too Large (414) responses received by the user agent since system startup. Inbound Request-URI Too Large responses indicate that requests issued by this system are being refused because the Request-URI is longer than the server is willing or able to interpret.")
_CSipStatsClientReqURITooLargeOuts_Type = Counter32
_CSipStatsClientReqURITooLargeOuts_Object = MibScalar
cSipStatsClientReqURITooLargeOuts = _CSipStatsClientReqURITooLargeOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 28),
    _CSipStatsClientReqURITooLargeOuts_Type()
)
cSipStatsClientReqURITooLargeOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqURITooLargeOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqURITooLargeOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.14")
if mibBuilder.loadTexts:
    cSipStatsClientReqURITooLargeOuts.setDescription("This object reflects the total number of Request-URI Too Large (414) responses sent by the user agent since system startup. Outbound Request-URI Too Large responses indicate that Request-URIs received by this system are longer than this system is willing or able to interpret.")
_CSipStatsClientNoSupMediaTypeIns_Type = Counter32
_CSipStatsClientNoSupMediaTypeIns_Object = MibScalar
cSipStatsClientNoSupMediaTypeIns = _CSipStatsClientNoSupMediaTypeIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 29),
    _CSipStatsClientNoSupMediaTypeIns_Type()
)
cSipStatsClientNoSupMediaTypeIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientNoSupMediaTypeIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientNoSupMediaTypeIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.15")
if mibBuilder.loadTexts:
    cSipStatsClientNoSupMediaTypeIns.setDescription("This object reflects the total number of Unsupported Media Type (415) responses received by the user agent since system startup. Inbound Unsupported Media Type responses indicate that requests issued by this system are being refused because the message body of the request is in a format not supported by the requested resource for the requested method.")
_CSipStatsClientNoSupMediaTypeOuts_Type = Counter32
_CSipStatsClientNoSupMediaTypeOuts_Object = MibScalar
cSipStatsClientNoSupMediaTypeOuts = _CSipStatsClientNoSupMediaTypeOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 30),
    _CSipStatsClientNoSupMediaTypeOuts_Type()
)
cSipStatsClientNoSupMediaTypeOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientNoSupMediaTypeOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientNoSupMediaTypeOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.15")
if mibBuilder.loadTexts:
    cSipStatsClientNoSupMediaTypeOuts.setDescription("This object reflects the total number of Unsupported Media Type (415) responses sent by the user agent since system startup. Outbound Unsupported Media Type responses indicate that the body of requests received by this system are in a format not supported by the requested resource for the requested method.")
_CSipStatsClientBadExtensionIns_Type = Counter32
_CSipStatsClientBadExtensionIns_Object = MibScalar
cSipStatsClientBadExtensionIns = _CSipStatsClientBadExtensionIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 31),
    _CSipStatsClientBadExtensionIns_Type()
)
cSipStatsClientBadExtensionIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientBadExtensionIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientBadExtensionIns.setReference("RFC 2543, Sections 5.1.1 & 7.5.16")
if mibBuilder.loadTexts:
    cSipStatsClientBadExtensionIns.setDescription("This object reflects the total number of Bad Extension (420) responses received by the user agent since system startup. Inbound Bad Extension responses indicate that the recipient did not understand the protocol extension specified in a Require header field.")
_CSipStatsClientBadExtensionOuts_Type = Counter32
_CSipStatsClientBadExtensionOuts_Object = MibScalar
cSipStatsClientBadExtensionOuts = _CSipStatsClientBadExtensionOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 32),
    _CSipStatsClientBadExtensionOuts_Type()
)
cSipStatsClientBadExtensionOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientBadExtensionOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientBadExtensionOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.16")
if mibBuilder.loadTexts:
    cSipStatsClientBadExtensionOuts.setDescription("This object reflects the total number of Bad Extension (420) responses sent by the user agent since system startup. Outbound Bad Extension responses indicate that this system did not understand the protocol extension specified in a Require header field of requests.")
_CSipStatsClientTempNotAvailIns_Type = Counter32
_CSipStatsClientTempNotAvailIns_Object = MibScalar
cSipStatsClientTempNotAvailIns = _CSipStatsClientTempNotAvailIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 33),
    _CSipStatsClientTempNotAvailIns_Type()
)
cSipStatsClientTempNotAvailIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientTempNotAvailIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientTempNotAvailIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.17")
if mibBuilder.loadTexts:
    cSipStatsClientTempNotAvailIns.setDescription("This object reflects the total number of Temporarily Not Available (480) responses received by the user agent since system startup. Inbound Temporarily Not Available responses indicate that the called party is currently unavailable.")
_CSipStatsClientTempNotAvailOuts_Type = Counter32
_CSipStatsClientTempNotAvailOuts_Object = MibScalar
cSipStatsClientTempNotAvailOuts = _CSipStatsClientTempNotAvailOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 34),
    _CSipStatsClientTempNotAvailOuts_Type()
)
cSipStatsClientTempNotAvailOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientTempNotAvailOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientTempNotAvailOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.17")
if mibBuilder.loadTexts:
    cSipStatsClientTempNotAvailOuts.setDescription("This object reflects the total number of Temporarily Not Available (480) responses sent by the user agent since system startup. Outbound Temporarily Not Available responses indicate that the called party's end system was contacted successfully but the called party is currently unavailable.")
_CSipStatsClientCallLegNoExistIns_Type = Counter32
_CSipStatsClientCallLegNoExistIns_Object = MibScalar
cSipStatsClientCallLegNoExistIns = _CSipStatsClientCallLegNoExistIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 35),
    _CSipStatsClientCallLegNoExistIns_Type()
)
cSipStatsClientCallLegNoExistIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientCallLegNoExistIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientCallLegNoExistIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.18")
if mibBuilder.loadTexts:
    cSipStatsClientCallLegNoExistIns.setDescription("This object reflects the total number of Call Leg/Transaction Does Not Exist (481) responses received by the user agent since system startup. Inbound Call Leg/Transaction Does Not Exist responses indicate that either BYE or CANCEL requests issued by this system were received by a server and not matching call leg or transaction existed.")
_CSipStatsClientCallLegNoExistOuts_Type = Counter32
_CSipStatsClientCallLegNoExistOuts_Object = MibScalar
cSipStatsClientCallLegNoExistOuts = _CSipStatsClientCallLegNoExistOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 36),
    _CSipStatsClientCallLegNoExistOuts_Type()
)
cSipStatsClientCallLegNoExistOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientCallLegNoExistOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientCallLegNoExistOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.18")
if mibBuilder.loadTexts:
    cSipStatsClientCallLegNoExistOuts.setDescription("This object reflects the total number of Call Leg/Transaction Does Not Exist (481) responses sent by the user agent since system startup. Outbound Call Leg/Transaction Does Not Exist responses indicate that BYE or CANCEL requests have been received by this system and not call leg or transaction matching that request exists.")
_CSipStatsClientLoopDetectedIns_Type = Counter32
_CSipStatsClientLoopDetectedIns_Object = MibScalar
cSipStatsClientLoopDetectedIns = _CSipStatsClientLoopDetectedIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 37),
    _CSipStatsClientLoopDetectedIns_Type()
)
cSipStatsClientLoopDetectedIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientLoopDetectedIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientLoopDetectedIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.19")
if mibBuilder.loadTexts:
    cSipStatsClientLoopDetectedIns.setDescription("This object reflects the total number of Loop Detected (482) responses received by the user agent since system startup. Inbound Loop Detected responses indicate that requests issued by this system were received at servers and the server found itself in the Via path more than once.")
_CSipStatsClientLoopDetectedOuts_Type = Counter32
_CSipStatsClientLoopDetectedOuts_Object = MibScalar
cSipStatsClientLoopDetectedOuts = _CSipStatsClientLoopDetectedOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 38),
    _CSipStatsClientLoopDetectedOuts_Type()
)
cSipStatsClientLoopDetectedOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientLoopDetectedOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientLoopDetectedOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.19")
if mibBuilder.loadTexts:
    cSipStatsClientLoopDetectedOuts.setDescription("This object reflects the total number of Loop Detected (482) responses sent by the user agent since system startup. Outbound Loop Detected responses indicate that requests received by this system contain a Via path with this system appearing more than once.")
_CSipStatsClientTooManyHopsIns_Type = Counter32
_CSipStatsClientTooManyHopsIns_Object = MibScalar
cSipStatsClientTooManyHopsIns = _CSipStatsClientTooManyHopsIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 39),
    _CSipStatsClientTooManyHopsIns_Type()
)
cSipStatsClientTooManyHopsIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientTooManyHopsIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientTooManyHopsIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.20")
if mibBuilder.loadTexts:
    cSipStatsClientTooManyHopsIns.setDescription("This object reflects the total number of Too Many Hops (483) responses received by the user agent since system startup. Inbound Too Many Hops responses indicate that requests issued by this system contain more Via entries (hops) than allowed by the Max-Forwards header field of the requests.")
_CSipStatsClientTooManyHopsOuts_Type = Counter32
_CSipStatsClientTooManyHopsOuts_Object = MibScalar
cSipStatsClientTooManyHopsOuts = _CSipStatsClientTooManyHopsOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 40),
    _CSipStatsClientTooManyHopsOuts_Type()
)
cSipStatsClientTooManyHopsOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientTooManyHopsOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientTooManyHopsOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.20")
if mibBuilder.loadTexts:
    cSipStatsClientTooManyHopsOuts.setDescription("This object reflects the total number of Too Many Hops (483) responses sent by the user agent since system startup. Outbound Too Many Hops responses indicate that requests received by this system contain more Via entries (hops) than are allowed by the Max-Forwards header field of the requests.")
_CSipStatsClientAddrIncompleteIns_Type = Counter32
_CSipStatsClientAddrIncompleteIns_Object = MibScalar
cSipStatsClientAddrIncompleteIns = _CSipStatsClientAddrIncompleteIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 41),
    _CSipStatsClientAddrIncompleteIns_Type()
)
cSipStatsClientAddrIncompleteIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientAddrIncompleteIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientAddrIncompleteIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.21")
if mibBuilder.loadTexts:
    cSipStatsClientAddrIncompleteIns.setDescription("This object reflects the total number of Address Incomplete (484) responses received by the user agent since system startup. Inbound Address Incomplete responses indicate that requests issued by this system had To addresses or Request-URIs that were incomplete.")
_CSipStatsClientAddrIncompleteOuts_Type = Counter32
_CSipStatsClientAddrIncompleteOuts_Object = MibScalar
cSipStatsClientAddrIncompleteOuts = _CSipStatsClientAddrIncompleteOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 42),
    _CSipStatsClientAddrIncompleteOuts_Type()
)
cSipStatsClientAddrIncompleteOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientAddrIncompleteOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientAddrIncompleteOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.21")
if mibBuilder.loadTexts:
    cSipStatsClientAddrIncompleteOuts.setDescription("This object reflects the total number of Address Incomplete (484) responses sent by the user agent since system startup. Outbound Address Incomplete responses indicate that requests received by this system had To addresses or Request-URIs that were incomplete.")
_CSipStatsClientAmbiguousIns_Type = Counter32
_CSipStatsClientAmbiguousIns_Object = MibScalar
cSipStatsClientAmbiguousIns = _CSipStatsClientAmbiguousIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 43),
    _CSipStatsClientAmbiguousIns_Type()
)
cSipStatsClientAmbiguousIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientAmbiguousIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientAmbiguousIns.setReference("RFC 2543, Sections 5.1.1 & 7.4.22")
if mibBuilder.loadTexts:
    cSipStatsClientAmbiguousIns.setDescription("This object reflects the total number of Ambiguous (485) responses received by the user agent since system startup. Inbound Ambiguous responses indicate that requests issued by this system provided ambiguous address information.")
_CSipStatsClientAmbiguousOuts_Type = Counter32
_CSipStatsClientAmbiguousOuts_Object = MibScalar
cSipStatsClientAmbiguousOuts = _CSipStatsClientAmbiguousOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 44),
    _CSipStatsClientAmbiguousOuts_Type()
)
cSipStatsClientAmbiguousOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientAmbiguousOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientAmbiguousOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.22")
if mibBuilder.loadTexts:
    cSipStatsClientAmbiguousOuts.setDescription("This object reflects the total number of Ambiguous (485) responses sent by the user agent since system startup. Outbound Ambiguous responses indicate that requests received by this system contained ambiguous address information.")
_CSipStatsClientBusyHereIns_Type = Counter32
_CSipStatsClientBusyHereIns_Object = MibScalar
cSipStatsClientBusyHereIns = _CSipStatsClientBusyHereIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 45),
    _CSipStatsClientBusyHereIns_Type()
)
cSipStatsClientBusyHereIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientBusyHereIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientBusyHereIns.setReference("RFC 2543, Section 5.1.1 & 7.4.23")
if mibBuilder.loadTexts:
    cSipStatsClientBusyHereIns.setDescription("This object reflects the total number of Busy Here (486) responses received by the user agent since system startup. Inbound Busy Here responses indicate that the called party is currently not willing or not able to take additional calls.")
_CSipStatsClientBusyHereOuts_Type = Counter32
_CSipStatsClientBusyHereOuts_Object = MibScalar
cSipStatsClientBusyHereOuts = _CSipStatsClientBusyHereOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 46),
    _CSipStatsClientBusyHereOuts_Type()
)
cSipStatsClientBusyHereOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientBusyHereOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientBusyHereOuts.setReference("RFC 2543, Sections 5.1.1 & 7.4.23")
if mibBuilder.loadTexts:
    cSipStatsClientBusyHereOuts.setDescription("This object reflects the total number of Busy Here (486) responses sent by the user agent since system startup. Outbound Busy Here responses indicate that the called party's end system was contacted successfully but the called party is currently not willing or able to take additional calls.")
_CSipStatsClientReqTermIns_Type = Counter32
_CSipStatsClientReqTermIns_Object = MibScalar
cSipStatsClientReqTermIns = _CSipStatsClientReqTermIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 47),
    _CSipStatsClientReqTermIns_Type()
)
cSipStatsClientReqTermIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqTermIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqTermIns.setReference("draft-ietf-sip-rfc2543bis-01.txt, Section 7.4.24.487")
if mibBuilder.loadTexts:
    cSipStatsClientReqTermIns.setDescription("This object reflects the total number of Request Terminated (487) responses received by the user agent since system startup. Request Terminated responses are issued if the original request was terminated via CANCEL or BYE.")
_CSipStatsClientReqTermOuts_Type = Counter32
_CSipStatsClientReqTermOuts_Object = MibScalar
cSipStatsClientReqTermOuts = _CSipStatsClientReqTermOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 48),
    _CSipStatsClientReqTermOuts_Type()
)
cSipStatsClientReqTermOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqTermOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqTermOuts.setReference("draft-ietf-sip-rfc2543bis-01.txt, Section 7.4.24.487")
if mibBuilder.loadTexts:
    cSipStatsClientReqTermOuts.setDescription("This object reflects the total number of Request Terminated (487) responses sent by the user agent since system startup. Request Terminated responses are issued if the original request was terminated via CANCEL or BYE.")
_CSipStatsClientNoAcceptHereIns_Type = Counter32
_CSipStatsClientNoAcceptHereIns_Object = MibScalar
cSipStatsClientNoAcceptHereIns = _CSipStatsClientNoAcceptHereIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 49),
    _CSipStatsClientNoAcceptHereIns_Type()
)
cSipStatsClientNoAcceptHereIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientNoAcceptHereIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientNoAcceptHereIns.setReference("draft-ietf-sip-rfc2543bis-01.txt, Section 7.4.24.488")
if mibBuilder.loadTexts:
    cSipStatsClientNoAcceptHereIns.setDescription("This object reflects the total number of Not Acceptable Here (488) responses received by the user agent since system startup. The response has the same meaning as 606 (Not Acceptable), but only applies to the specific entity addressed by the Request-URI and the request may succeed elsewhere.")
_CSipStatsClientNoAcceptHereOuts_Type = Counter32
_CSipStatsClientNoAcceptHereOuts_Object = MibScalar
cSipStatsClientNoAcceptHereOuts = _CSipStatsClientNoAcceptHereOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 50),
    _CSipStatsClientNoAcceptHereOuts_Type()
)
cSipStatsClientNoAcceptHereOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientNoAcceptHereOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientNoAcceptHereOuts.setReference("draft-ietf-sip-rfc2543bis-01.txt, Section 7.4.24.488")
if mibBuilder.loadTexts:
    cSipStatsClientNoAcceptHereOuts.setDescription("This object reflects the total number of Not Acceptable Here (488) responses sent by the user agent since system startup. The response has the same meaning as 606 (Not Acceptable), but only applies to the specific entity addressed by the Request-URI and the request may succeed elsewhere.")
_CSipStatsClientBadEventIns_Type = Counter32
_CSipStatsClientBadEventIns_Object = MibScalar
cSipStatsClientBadEventIns = _CSipStatsClientBadEventIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 51),
    _CSipStatsClientBadEventIns_Type()
)
cSipStatsClientBadEventIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientBadEventIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientBadEventIns.setDescription("This object reflects the total number of BadEvent (489) responses received by the user agent since system startup.")
_CSipStatsClientBadEventOuts_Type = Counter32
_CSipStatsClientBadEventOuts_Object = MibScalar
cSipStatsClientBadEventOuts = _CSipStatsClientBadEventOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 52),
    _CSipStatsClientBadEventOuts_Type()
)
cSipStatsClientBadEventOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientBadEventOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientBadEventOuts.setDescription("This object reflects the total number of BadEvent (489) responses sent by the user agent since system startup.")
_CSipStatsClientSTTooSmallIns_Type = Counter32
_CSipStatsClientSTTooSmallIns_Object = MibScalar
cSipStatsClientSTTooSmallIns = _CSipStatsClientSTTooSmallIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 53),
    _CSipStatsClientSTTooSmallIns_Type()
)
cSipStatsClientSTTooSmallIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientSTTooSmallIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientSTTooSmallIns.setDescription("This object reflects the total number of SessionTimerTooSmall (422) responses received by the user agent since system startup.")
_CSipStatsClientSTTooSmallOuts_Type = Counter32
_CSipStatsClientSTTooSmallOuts_Object = MibScalar
cSipStatsClientSTTooSmallOuts = _CSipStatsClientSTTooSmallOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 54),
    _CSipStatsClientSTTooSmallOuts_Type()
)
cSipStatsClientSTTooSmallOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientSTTooSmallOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientSTTooSmallOuts.setDescription("This object reflects the total number of SessionTimerTooSmall (422) responses sent by the user agent since system startup.")
_CSipStatsClientReqPendingIns_Type = Counter32
_CSipStatsClientReqPendingIns_Object = MibScalar
cSipStatsClientReqPendingIns = _CSipStatsClientReqPendingIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 55),
    _CSipStatsClientReqPendingIns_Type()
)
cSipStatsClientReqPendingIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqPendingIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqPendingIns.setDescription("This object reflects the total number of RequestPending (491) responses received by the user agent since system startup.")
_CSipStatsClientReqPendingOuts_Type = Counter32
_CSipStatsClientReqPendingOuts_Object = MibScalar
cSipStatsClientReqPendingOuts = _CSipStatsClientReqPendingOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 4, 56),
    _CSipStatsClientReqPendingOuts_Type()
)
cSipStatsClientReqPendingOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsClientReqPendingOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsClientReqPendingOuts.setDescription("This object reflects the total number of RequestPending (491) responses sent by the user agent since system startup.")
_CSipStatsErrServer_ObjectIdentity = ObjectIdentity
cSipStatsErrServer = _CSipStatsErrServer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5)
)
_CSipStatsServerIntErrorIns_Type = Counter32
_CSipStatsServerIntErrorIns_Object = MibScalar
cSipStatsServerIntErrorIns = _CSipStatsServerIntErrorIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 1),
    _CSipStatsServerIntErrorIns_Type()
)
cSipStatsServerIntErrorIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerIntErrorIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerIntErrorIns.setReference("RFC 2543, Sections 5.1.1 & 7.5.1")
if mibBuilder.loadTexts:
    cSipStatsServerIntErrorIns.setDescription("This object reflects the total number of Internal Server Error (500) responses received by the user agent since system startup. Inbound Internal Server Error responses indicate that servers to which this system is sending requests have encountered unexpected conditions that prevent them from fulfilling the requests.")
_CSipStatsServerIntErrorOuts_Type = Counter32
_CSipStatsServerIntErrorOuts_Object = MibScalar
cSipStatsServerIntErrorOuts = _CSipStatsServerIntErrorOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 2),
    _CSipStatsServerIntErrorOuts_Type()
)
cSipStatsServerIntErrorOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerIntErrorOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerIntErrorOuts.setReference("RFC 2543, Sections 5.1.1 & 7.5.1")
if mibBuilder.loadTexts:
    cSipStatsServerIntErrorOuts.setDescription("This object reflects the total number of Internal Server Error (500) responses sent by the user agent since system startup. Outbound Internal Server Error responses indicate that this system has encountered unexpected conditions that prevent it from fulfilling received requests.")
_CSipStatsServerNotImplementedIns_Type = Counter32
_CSipStatsServerNotImplementedIns_Object = MibScalar
cSipStatsServerNotImplementedIns = _CSipStatsServerNotImplementedIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 3),
    _CSipStatsServerNotImplementedIns_Type()
)
cSipStatsServerNotImplementedIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerNotImplementedIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerNotImplementedIns.setReference("RFC 2543, Sections 5.1.1 & 7.5.2")
if mibBuilder.loadTexts:
    cSipStatsServerNotImplementedIns.setDescription("This object reflects the total number of Not Implemented (501) responses received by the user agent since system startup. Inbound Not Implemented responses indicate that servers to which this system is sending requests do not support the functionality required to fulfill the requests.")
_CSipStatsServerNotImplementedOuts_Type = Counter32
_CSipStatsServerNotImplementedOuts_Object = MibScalar
cSipStatsServerNotImplementedOuts = _CSipStatsServerNotImplementedOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 4),
    _CSipStatsServerNotImplementedOuts_Type()
)
cSipStatsServerNotImplementedOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerNotImplementedOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerNotImplementedOuts.setReference("RFC 2543, Sections 5.1.1 & 7.5.2")
if mibBuilder.loadTexts:
    cSipStatsServerNotImplementedOuts.setDescription("This object reflects the total number of Not Implemented (501) responses sent by the user agent since system startup. Outbound Not Implemented responses indicate that this system does not support the functionality required to fulfill the requests.")
_CSipStatsServerBadGatewayIns_Type = Counter32
_CSipStatsServerBadGatewayIns_Object = MibScalar
cSipStatsServerBadGatewayIns = _CSipStatsServerBadGatewayIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 5),
    _CSipStatsServerBadGatewayIns_Type()
)
cSipStatsServerBadGatewayIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerBadGatewayIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerBadGatewayIns.setReference("RFC 2543, Sections 5.1.1 & 7.5.3")
if mibBuilder.loadTexts:
    cSipStatsServerBadGatewayIns.setDescription("This object reflects the total number of Bad Gateway (502) responses received by the user agent since system startup.")
_CSipStatsServerBadGatewayOuts_Type = Counter32
_CSipStatsServerBadGatewayOuts_Object = MibScalar
cSipStatsServerBadGatewayOuts = _CSipStatsServerBadGatewayOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 6),
    _CSipStatsServerBadGatewayOuts_Type()
)
cSipStatsServerBadGatewayOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerBadGatewayOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerBadGatewayOuts.setReference("RFC 2543, Sections 5.1.1 & 7.5.3")
if mibBuilder.loadTexts:
    cSipStatsServerBadGatewayOuts.setDescription("This object reflects the total number of Bad Gateway (502) responses sent by the user agent since system startup.")
_CSipStatsServerServiceUnavailIns_Type = Counter32
_CSipStatsServerServiceUnavailIns_Object = MibScalar
cSipStatsServerServiceUnavailIns = _CSipStatsServerServiceUnavailIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 7),
    _CSipStatsServerServiceUnavailIns_Type()
)
cSipStatsServerServiceUnavailIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerServiceUnavailIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerServiceUnavailIns.setReference("RFC 2543, Sections 5.1.1 & 7.5.4")
if mibBuilder.loadTexts:
    cSipStatsServerServiceUnavailIns.setDescription("This object reflects the total number of Service Unavailable (503) responses received by the user agent since system startup. Inbound Service Unavailable responses indicate that the server servicing this system's request is temporarily unavailable to handle the request.")
_CSipStatsServerServiceUnavailOuts_Type = Counter32
_CSipStatsServerServiceUnavailOuts_Object = MibScalar
cSipStatsServerServiceUnavailOuts = _CSipStatsServerServiceUnavailOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 8),
    _CSipStatsServerServiceUnavailOuts_Type()
)
cSipStatsServerServiceUnavailOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerServiceUnavailOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerServiceUnavailOuts.setReference("RFC 2543, Sections 5.1.1 & 7.5.4")
if mibBuilder.loadTexts:
    cSipStatsServerServiceUnavailOuts.setDescription("This object reflects the total number of Service Unavailable (503) responses sent by the user agent since system startup. Outbound Service Unavailable responses indicate that this system is temporarily unable to handle received requests.")
_CSipStatsServerGatewayTimeoutIns_Type = Counter32
_CSipStatsServerGatewayTimeoutIns_Object = MibScalar
cSipStatsServerGatewayTimeoutIns = _CSipStatsServerGatewayTimeoutIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 9),
    _CSipStatsServerGatewayTimeoutIns_Type()
)
cSipStatsServerGatewayTimeoutIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerGatewayTimeoutIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerGatewayTimeoutIns.setReference("RFC 2543, Sections 5.1.1 & 7.5.5")
if mibBuilder.loadTexts:
    cSipStatsServerGatewayTimeoutIns.setDescription("This object reflects the total number of Gateway Time-out (504) responses received by the user agent since system startup. Inbound Gateway Time-out responses indicate that the server attempting to complete this system's request did not receive a timely response from yet another system it was accessing to complete the request.")
_CSipStatsServerGatewayTimeoutOuts_Type = Counter32
_CSipStatsServerGatewayTimeoutOuts_Object = MibScalar
cSipStatsServerGatewayTimeoutOuts = _CSipStatsServerGatewayTimeoutOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 10),
    _CSipStatsServerGatewayTimeoutOuts_Type()
)
cSipStatsServerGatewayTimeoutOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerGatewayTimeoutOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerGatewayTimeoutOuts.setReference("RFC 2543, Sections 5.1.1 & 7.5.5")
if mibBuilder.loadTexts:
    cSipStatsServerGatewayTimeoutOuts.setDescription("This object reflects the total number of Gateway Time-out (504) responses sent by the user agent since system startup. Outbound Gateway Time-out responses indicate that this system did not receive a timely response from the system it had accessed to assist in completing a received request.")
_CSipStatsServerBadSipVersionIns_Type = Counter32
_CSipStatsServerBadSipVersionIns_Object = MibScalar
cSipStatsServerBadSipVersionIns = _CSipStatsServerBadSipVersionIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 11),
    _CSipStatsServerBadSipVersionIns_Type()
)
cSipStatsServerBadSipVersionIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerBadSipVersionIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerBadSipVersionIns.setReference("RFC 2543, Sections 5.1.1 & 7.5.6")
if mibBuilder.loadTexts:
    cSipStatsServerBadSipVersionIns.setDescription("This object reflects the total number of SIP Version Not Supported (505) responses received by the user agent since system startup. Inbound SIP Version Not Supported responses indicate that the server does not support, or refuses to support, the SIP protocol version that was used in the request message.")
_CSipStatsServerBadSipVersionOuts_Type = Counter32
_CSipStatsServerBadSipVersionOuts_Object = MibScalar
cSipStatsServerBadSipVersionOuts = _CSipStatsServerBadSipVersionOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 12),
    _CSipStatsServerBadSipVersionOuts_Type()
)
cSipStatsServerBadSipVersionOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerBadSipVersionOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerBadSipVersionOuts.setReference("RFC 2543, Sections 5.1.1 & 7.5.6")
if mibBuilder.loadTexts:
    cSipStatsServerBadSipVersionOuts.setDescription("This object reflects the total number of SIP Version Not Supported (505) responses sent by the user agent since system startup. Outbound SIP Version Not Supported responses indicate that this system does not support, or refuses to support, the SIP protocol version used in received requests.")
_CSipStatsServerPrecondFailureIns_Type = Counter32
_CSipStatsServerPrecondFailureIns_Object = MibScalar
cSipStatsServerPrecondFailureIns = _CSipStatsServerPrecondFailureIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 13),
    _CSipStatsServerPrecondFailureIns_Type()
)
cSipStatsServerPrecondFailureIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerPrecondFailureIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerPrecondFailureIns.setReference("draft-manyfolks-sip-resource-01.txt, Section 6")
if mibBuilder.loadTexts:
    cSipStatsServerPrecondFailureIns.setDescription("This object reflects the total number of Precondition Failure (580) responses received by the user agent since system startup. This response is returned by a UAS if it is unable to perform the mandatory preconditions for the session.")
_CSipStatsServerPrecondFailureOuts_Type = Counter32
_CSipStatsServerPrecondFailureOuts_Object = MibScalar
cSipStatsServerPrecondFailureOuts = _CSipStatsServerPrecondFailureOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 5, 14),
    _CSipStatsServerPrecondFailureOuts_Type()
)
cSipStatsServerPrecondFailureOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsServerPrecondFailureOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsServerPrecondFailureOuts.setReference("draft-manyfolks-sip-resource-01.txt, Section 6")
if mibBuilder.loadTexts:
    cSipStatsServerPrecondFailureOuts.setDescription("This object reflects the total number of Precondition Failure (580) responses sent by the user agent since system startup. This response is returned by a UAS if it is unable to perform the mandatory preconditions for the session.")
_CSipStatsGlobalFail_ObjectIdentity = ObjectIdentity
cSipStatsGlobalFail = _CSipStatsGlobalFail_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6)
)
_CSipStatsGlobalBusyEverywhereIns_Type = Counter32
_CSipStatsGlobalBusyEverywhereIns_Object = MibScalar
cSipStatsGlobalBusyEverywhereIns = _CSipStatsGlobalBusyEverywhereIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6, 1),
    _CSipStatsGlobalBusyEverywhereIns_Type()
)
cSipStatsGlobalBusyEverywhereIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsGlobalBusyEverywhereIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsGlobalBusyEverywhereIns.setReference("RFC 2543, Sections 5.1.1 & 7.6.1")
if mibBuilder.loadTexts:
    cSipStatsGlobalBusyEverywhereIns.setDescription("This object reflects the total number of Busy Everywhere (600) responses received by the user agent since system startup. Inbound Busy Everywhere responses indicate that the called party's end system was contacted successfully but the called party is busy and does not wish to take the call at this time.")
_CSipStatsGlobalBusyEverywhereOuts_Type = Counter32
_CSipStatsGlobalBusyEverywhereOuts_Object = MibScalar
cSipStatsGlobalBusyEverywhereOuts = _CSipStatsGlobalBusyEverywhereOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6, 2),
    _CSipStatsGlobalBusyEverywhereOuts_Type()
)
cSipStatsGlobalBusyEverywhereOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsGlobalBusyEverywhereOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsGlobalBusyEverywhereOuts.setReference("RFC 2543, Sections 5.1.1 & 7.6.1")
if mibBuilder.loadTexts:
    cSipStatsGlobalBusyEverywhereOuts.setDescription("This object reflects the total number of Busy Everywhere (600) responses sent by the user agent since system startup. Outbound Busy Everywhere responses indicate that this system has successfully contacted a called party's end system and the called party does not wish to take the call at this time.")
_CSipStatsGlobalDeclineIns_Type = Counter32
_CSipStatsGlobalDeclineIns_Object = MibScalar
cSipStatsGlobalDeclineIns = _CSipStatsGlobalDeclineIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6, 3),
    _CSipStatsGlobalDeclineIns_Type()
)
cSipStatsGlobalDeclineIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsGlobalDeclineIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsGlobalDeclineIns.setReference("RFC 2543, Sections 5.1.1 & 7.6.2")
if mibBuilder.loadTexts:
    cSipStatsGlobalDeclineIns.setDescription("This object reflects the total number of Decline (603) responses received by the user agent since system startup. Decline responses indicate that the called party's end system was contacted successfully but the called party explicitly does not wish to, or cannot, participate.")
_CSipStatsGlobalDeclineOuts_Type = Counter32
_CSipStatsGlobalDeclineOuts_Object = MibScalar
cSipStatsGlobalDeclineOuts = _CSipStatsGlobalDeclineOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6, 4),
    _CSipStatsGlobalDeclineOuts_Type()
)
cSipStatsGlobalDeclineOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsGlobalDeclineOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsGlobalDeclineOuts.setReference("RFC 2543, Sections 5.1.1 & 7.6.2")
if mibBuilder.loadTexts:
    cSipStatsGlobalDeclineOuts.setDescription("This object reflects the total number of Decline (603) responses sent by the user agent since system startup. Outbound Decline responses indicate that this system has successfully contacted a called party's end system and the called party explicitly does not wish to, or cannot, participate.")
_CSipStatsGlobalNotAnywhereIns_Type = Counter32
_CSipStatsGlobalNotAnywhereIns_Object = MibScalar
cSipStatsGlobalNotAnywhereIns = _CSipStatsGlobalNotAnywhereIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6, 5),
    _CSipStatsGlobalNotAnywhereIns_Type()
)
cSipStatsGlobalNotAnywhereIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAnywhereIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAnywhereIns.setReference("RFC 2543, Sections 5.1.1 & 7.6.3")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAnywhereIns.setDescription("This object reflects the total number of Does Not Exist Anywhere (604) responses received by the user agent since system startup. Inbound Does Not Exist Anywhere responses indicate that the server handling this system's request has authoritative information that the called party indicated in the To request field does not exist anywhere.")
_CSipStatsGlobalNotAnywhereOuts_Type = Counter32
_CSipStatsGlobalNotAnywhereOuts_Object = MibScalar
cSipStatsGlobalNotAnywhereOuts = _CSipStatsGlobalNotAnywhereOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6, 6),
    _CSipStatsGlobalNotAnywhereOuts_Type()
)
cSipStatsGlobalNotAnywhereOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAnywhereOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAnywhereOuts.setReference("RFC 2543, Sections 5.1.1 & 7.6.3")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAnywhereOuts.setDescription("This object reflects the total number of Does Not Exist Anywhere (604) responses sent by the user agent since system startup. Outbound Does Not Exist Anywhere responses indicate that this system has authoritative information that the called party in the To field of received requests does not exist anywhere.")
_CSipStatsGlobalNotAcceptableIns_Type = Counter32
_CSipStatsGlobalNotAcceptableIns_Object = MibScalar
cSipStatsGlobalNotAcceptableIns = _CSipStatsGlobalNotAcceptableIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6, 7),
    _CSipStatsGlobalNotAcceptableIns_Type()
)
cSipStatsGlobalNotAcceptableIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAcceptableIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAcceptableIns.setReference("RFC 2543, Sections 5.1.1 & 7.6.4")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAcceptableIns.setDescription("This object reflects the total number of Not Acceptable (606) responses received by the user agent since system startup. Inbound Not Acceptable responses indicate that the called party's end system was contacted successfully but some aspect of the session description is not acceptable.")
_CSipStatsGlobalNotAcceptableOuts_Type = Counter32
_CSipStatsGlobalNotAcceptableOuts_Object = MibScalar
cSipStatsGlobalNotAcceptableOuts = _CSipStatsGlobalNotAcceptableOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 6, 8),
    _CSipStatsGlobalNotAcceptableOuts_Type()
)
cSipStatsGlobalNotAcceptableOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAcceptableOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAcceptableOuts.setReference("RFC 2543, Sections 5.1.1 & 7.6.4")
if mibBuilder.loadTexts:
    cSipStatsGlobalNotAcceptableOuts.setDescription("This object reflects the total number of Not Acceptable (606) responses sent by the user agent since system startup. Outbound Not Acceptable responses indicate that the called party wishes to communicate, but cannot adequately support the session described in the request.")
_CSipStatsTraffic_ObjectIdentity = ObjectIdentity
cSipStatsTraffic = _CSipStatsTraffic_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7)
)
_CSipStatsTrafficInviteIns_Type = Counter32
_CSipStatsTrafficInviteIns_Object = MibScalar
cSipStatsTrafficInviteIns = _CSipStatsTrafficInviteIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 1),
    _CSipStatsTrafficInviteIns_Type()
)
cSipStatsTrafficInviteIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficInviteIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficInviteIns.setReference("RFC 2543, Section 4.2.1")
if mibBuilder.loadTexts:
    cSipStatsTrafficInviteIns.setDescription("This object reflects the total number of INVITE requests received by the user agent since system startup.")
_CSipStatsTrafficInviteOuts_Type = Counter32
_CSipStatsTrafficInviteOuts_Object = MibScalar
cSipStatsTrafficInviteOuts = _CSipStatsTrafficInviteOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 2),
    _CSipStatsTrafficInviteOuts_Type()
)
cSipStatsTrafficInviteOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficInviteOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficInviteOuts.setReference("RFC 2543, Section 4.2.1")
if mibBuilder.loadTexts:
    cSipStatsTrafficInviteOuts.setDescription("This object reflects the total number of INVITE requests sent by the user agent.")
_CSipStatsTrafficAckIns_Type = Counter32
_CSipStatsTrafficAckIns_Object = MibScalar
cSipStatsTrafficAckIns = _CSipStatsTrafficAckIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 3),
    _CSipStatsTrafficAckIns_Type()
)
cSipStatsTrafficAckIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficAckIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficAckIns.setReference("RFC 2543, Section 4.2.2")
if mibBuilder.loadTexts:
    cSipStatsTrafficAckIns.setDescription("This object reflects the total number of ACK requests received by the user agent since system startup.")
_CSipStatsTrafficAckOuts_Type = Counter32
_CSipStatsTrafficAckOuts_Object = MibScalar
cSipStatsTrafficAckOuts = _CSipStatsTrafficAckOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 4),
    _CSipStatsTrafficAckOuts_Type()
)
cSipStatsTrafficAckOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficAckOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficAckOuts.setReference("RFC 2543, Section 4.2.2")
if mibBuilder.loadTexts:
    cSipStatsTrafficAckOuts.setDescription("This object reflects the total number of ACK requests sent by the user agent.")
_CSipStatsTrafficByeIns_Type = Counter32
_CSipStatsTrafficByeIns_Object = MibScalar
cSipStatsTrafficByeIns = _CSipStatsTrafficByeIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 5),
    _CSipStatsTrafficByeIns_Type()
)
cSipStatsTrafficByeIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficByeIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficByeIns.setReference("RFC 2543, Section 4.2.4")
if mibBuilder.loadTexts:
    cSipStatsTrafficByeIns.setDescription("This object reflects the total number of BYE requests received by the user agent since system startup.")
_CSipStatsTrafficByeOuts_Type = Counter32
_CSipStatsTrafficByeOuts_Object = MibScalar
cSipStatsTrafficByeOuts = _CSipStatsTrafficByeOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 6),
    _CSipStatsTrafficByeOuts_Type()
)
cSipStatsTrafficByeOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficByeOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficByeOuts.setReference("RFC 2543, Section 4.2.4")
if mibBuilder.loadTexts:
    cSipStatsTrafficByeOuts.setDescription("This object reflects the total number of BYE requests sent by the user agent.")
_CSipStatsTrafficCancelIns_Type = Counter32
_CSipStatsTrafficCancelIns_Object = MibScalar
cSipStatsTrafficCancelIns = _CSipStatsTrafficCancelIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 7),
    _CSipStatsTrafficCancelIns_Type()
)
cSipStatsTrafficCancelIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficCancelIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficCancelIns.setReference("RFC 2543, Section 4.2.5")
if mibBuilder.loadTexts:
    cSipStatsTrafficCancelIns.setDescription("This object reflects the total number of CANCEL requests received by the user agent since system startup.")
_CSipStatsTrafficCancelOuts_Type = Counter32
_CSipStatsTrafficCancelOuts_Object = MibScalar
cSipStatsTrafficCancelOuts = _CSipStatsTrafficCancelOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 8),
    _CSipStatsTrafficCancelOuts_Type()
)
cSipStatsTrafficCancelOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficCancelOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficCancelOuts.setReference("RFC 2543, Section 4.2.5")
if mibBuilder.loadTexts:
    cSipStatsTrafficCancelOuts.setDescription("This object reflects the total number of CANCEL requests sent by the user agent.")
_CSipStatsTrafficOptionsIns_Type = Counter32
_CSipStatsTrafficOptionsIns_Object = MibScalar
cSipStatsTrafficOptionsIns = _CSipStatsTrafficOptionsIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 9),
    _CSipStatsTrafficOptionsIns_Type()
)
cSipStatsTrafficOptionsIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficOptionsIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficOptionsIns.setReference("RFC 2543, Section 4.2.3")
if mibBuilder.loadTexts:
    cSipStatsTrafficOptionsIns.setDescription("This object reflects the total number of OPTIONS requests received by the user agent since system startup.")
_CSipStatsTrafficOptionsOuts_Type = Counter32
_CSipStatsTrafficOptionsOuts_Object = MibScalar
cSipStatsTrafficOptionsOuts = _CSipStatsTrafficOptionsOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 10),
    _CSipStatsTrafficOptionsOuts_Type()
)
cSipStatsTrafficOptionsOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficOptionsOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficOptionsOuts.setReference("RFC 2543, Section 4.2.3")
if mibBuilder.loadTexts:
    cSipStatsTrafficOptionsOuts.setDescription("This object reflects the total number of OPTIONS requests sent by the user agent.")
_CSipStatsTrafficRegisterIns_Type = Counter32
_CSipStatsTrafficRegisterIns_Object = MibScalar
cSipStatsTrafficRegisterIns = _CSipStatsTrafficRegisterIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 11),
    _CSipStatsTrafficRegisterIns_Type()
)
cSipStatsTrafficRegisterIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficRegisterIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficRegisterIns.setReference("RFC 2543, Section 4.2.6")
if mibBuilder.loadTexts:
    cSipStatsTrafficRegisterIns.setDescription("This object reflects the total number of REGISTER requests received by the user agent since system startup.")
_CSipStatsTrafficRegisterOuts_Type = Counter32
_CSipStatsTrafficRegisterOuts_Object = MibScalar
cSipStatsTrafficRegisterOuts = _CSipStatsTrafficRegisterOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 12),
    _CSipStatsTrafficRegisterOuts_Type()
)
cSipStatsTrafficRegisterOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficRegisterOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficRegisterOuts.setReference("RFC 2543, Section 4.2.6")
if mibBuilder.loadTexts:
    cSipStatsTrafficRegisterOuts.setDescription("This object reflects the total number of REGISTER requests sent by the user agent since system startup.")
_CSipStatsTrafficCometIns_Type = Counter32
_CSipStatsTrafficCometIns_Object = MibScalar
cSipStatsTrafficCometIns = _CSipStatsTrafficCometIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 13),
    _CSipStatsTrafficCometIns_Type()
)
cSipStatsTrafficCometIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficCometIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficCometIns.setReference("draft-manyfolks-sip-resource-01.txt, Section 5")
if mibBuilder.loadTexts:
    cSipStatsTrafficCometIns.setDescription("This object reflects the total number of COndition MET requests received by the user agent since system startup.")
_CSipStatsTrafficCometOuts_Type = Counter32
_CSipStatsTrafficCometOuts_Object = MibScalar
cSipStatsTrafficCometOuts = _CSipStatsTrafficCometOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 14),
    _CSipStatsTrafficCometOuts_Type()
)
cSipStatsTrafficCometOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficCometOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficCometOuts.setReference("draft-manyfolks-sip-resource-01.txt, Section 5")
if mibBuilder.loadTexts:
    cSipStatsTrafficCometOuts.setDescription("This object reflects the total number of COndition MET requests sent by the user agent since system startup.")
_CSipStatsTrafficPrackIns_Type = Counter32
_CSipStatsTrafficPrackIns_Object = MibScalar
cSipStatsTrafficPrackIns = _CSipStatsTrafficPrackIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 15),
    _CSipStatsTrafficPrackIns_Type()
)
cSipStatsTrafficPrackIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficPrackIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficPrackIns.setReference("draft-ietf-sip-100rel-02.txt")
if mibBuilder.loadTexts:
    cSipStatsTrafficPrackIns.setDescription("This object reflects the total number of PRovisonal ACKnowledgement requests received by the user agent since system startup.")
_CSipStatsTrafficPrackOuts_Type = Counter32
_CSipStatsTrafficPrackOuts_Object = MibScalar
cSipStatsTrafficPrackOuts = _CSipStatsTrafficPrackOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 16),
    _CSipStatsTrafficPrackOuts_Type()
)
cSipStatsTrafficPrackOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficPrackOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficPrackOuts.setReference("draft-ietf-sip-100rel-02.txt")
if mibBuilder.loadTexts:
    cSipStatsTrafficPrackOuts.setDescription("This object reflects the total number of PRovisonal ACKnowledgement requests sent by the user agent since system startup.")
_CSipStatsTrafficReferIns_Type = Counter32
_CSipStatsTrafficReferIns_Object = MibScalar
cSipStatsTrafficReferIns = _CSipStatsTrafficReferIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 17),
    _CSipStatsTrafficReferIns_Type()
)
cSipStatsTrafficReferIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficReferIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficReferIns.setDescription("This object reflects the total number of Refer requests received by the user agent since system startup.")
_CSipStatsTrafficReferOuts_Type = Counter32
_CSipStatsTrafficReferOuts_Object = MibScalar
cSipStatsTrafficReferOuts = _CSipStatsTrafficReferOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 18),
    _CSipStatsTrafficReferOuts_Type()
)
cSipStatsTrafficReferOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficReferOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficReferOuts.setDescription("This object reflects the total number of Refer requests sent by the user agent since system startup.")
_CSipStatsTrafficNotifyIns_Type = Counter32
_CSipStatsTrafficNotifyIns_Object = MibScalar
cSipStatsTrafficNotifyIns = _CSipStatsTrafficNotifyIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 19),
    _CSipStatsTrafficNotifyIns_Type()
)
cSipStatsTrafficNotifyIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficNotifyIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficNotifyIns.setDescription("This object reflects the total number of Notify requests received by the user agent since system startup.")
_CSipStatsTrafficNotifyOuts_Type = Counter32
_CSipStatsTrafficNotifyOuts_Object = MibScalar
cSipStatsTrafficNotifyOuts = _CSipStatsTrafficNotifyOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 20),
    _CSipStatsTrafficNotifyOuts_Type()
)
cSipStatsTrafficNotifyOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficNotifyOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficNotifyOuts.setDescription("This object reflects the total number of Notify requests sent by the user agent since system startup.")
_CSipStatsTrafficInfoIns_Type = Counter32
_CSipStatsTrafficInfoIns_Object = MibScalar
cSipStatsTrafficInfoIns = _CSipStatsTrafficInfoIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 21),
    _CSipStatsTrafficInfoIns_Type()
)
cSipStatsTrafficInfoIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficInfoIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficInfoIns.setDescription("This object reflects the total number of Info requests received by the user agent since system startup.")
_CSipStatsTrafficInfoOuts_Type = Counter32
_CSipStatsTrafficInfoOuts_Object = MibScalar
cSipStatsTrafficInfoOuts = _CSipStatsTrafficInfoOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 22),
    _CSipStatsTrafficInfoOuts_Type()
)
cSipStatsTrafficInfoOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficInfoOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficInfoOuts.setDescription("This object reflects the total number of Info requests sent by the user agent since system startup.")
_CSipStatsTrafficSubscribeIns_Type = Counter32
_CSipStatsTrafficSubscribeIns_Object = MibScalar
cSipStatsTrafficSubscribeIns = _CSipStatsTrafficSubscribeIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 23),
    _CSipStatsTrafficSubscribeIns_Type()
)
cSipStatsTrafficSubscribeIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficSubscribeIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficSubscribeIns.setDescription("This object reflects the total number of Subscribe requests received by the user agent since system startup.")
_CSipStatsTrafficSubscribeOuts_Type = Counter32
_CSipStatsTrafficSubscribeOuts_Object = MibScalar
cSipStatsTrafficSubscribeOuts = _CSipStatsTrafficSubscribeOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 24),
    _CSipStatsTrafficSubscribeOuts_Type()
)
cSipStatsTrafficSubscribeOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficSubscribeOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficSubscribeOuts.setDescription("This object reflects the total number of Subscribe requests sent by the user agent since system startup.")
_CSipStatsTrafficUpdateIns_Type = Counter32
_CSipStatsTrafficUpdateIns_Object = MibScalar
cSipStatsTrafficUpdateIns = _CSipStatsTrafficUpdateIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 25),
    _CSipStatsTrafficUpdateIns_Type()
)
cSipStatsTrafficUpdateIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficUpdateIns.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficUpdateIns.setDescription("This object reflects the total number of Update requests received by the user agent since system startup.")
_CSipStatsTrafficUpdateOuts_Type = Counter32
_CSipStatsTrafficUpdateOuts_Object = MibScalar
cSipStatsTrafficUpdateOuts = _CSipStatsTrafficUpdateOuts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 7, 26),
    _CSipStatsTrafficUpdateOuts_Type()
)
cSipStatsTrafficUpdateOuts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsTrafficUpdateOuts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsTrafficUpdateOuts.setDescription("This object reflects the total number of Update requests sent by the user agent since system startup.")
_CSipStatsRetry_ObjectIdentity = ObjectIdentity
cSipStatsRetry = _CSipStatsRetry_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8)
)
_CSipStatsRetryInvites_Type = Counter32
_CSipStatsRetryInvites_Object = MibScalar
cSipStatsRetryInvites = _CSipStatsRetryInvites_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 1),
    _CSipStatsRetryInvites_Type()
)
cSipStatsRetryInvites.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryInvites.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryInvites.setDescription("This object reflects the total number of INVITE retries that have been sent by the user agent since system startup. If the number of 'first attempt' INVITES is of interest, subtract the value of this object from cSipStatsTrafficInviteOut.")
_CSipStatsRetryByes_Type = Counter32
_CSipStatsRetryByes_Object = MibScalar
cSipStatsRetryByes = _CSipStatsRetryByes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 2),
    _CSipStatsRetryByes_Type()
)
cSipStatsRetryByes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryByes.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryByes.setDescription("This object reflects the total number of BYE retries that have been sent by the user agent since system startup.")
_CSipStatsRetryCancels_Type = Counter32
_CSipStatsRetryCancels_Object = MibScalar
cSipStatsRetryCancels = _CSipStatsRetryCancels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 3),
    _CSipStatsRetryCancels_Type()
)
cSipStatsRetryCancels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryCancels.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryCancels.setDescription("This object reflects the total number of CANCEL retries that have been sent by the user agent since system startup.")
_CSipStatsRetryRegisters_Type = Counter32
_CSipStatsRetryRegisters_Object = MibScalar
cSipStatsRetryRegisters = _CSipStatsRetryRegisters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 4),
    _CSipStatsRetryRegisters_Type()
)
cSipStatsRetryRegisters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryRegisters.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryRegisters.setDescription("This object reflects the total number of REGISTER retries that have been sent by the user agent since system startup.")
_CSipStatsRetryResponses_Type = Counter32
_CSipStatsRetryResponses_Object = MibScalar
cSipStatsRetryResponses = _CSipStatsRetryResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 5),
    _CSipStatsRetryResponses_Type()
)
cSipStatsRetryResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryResponses.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryResponses.setDescription("This object reflects the total number of Response (while expecting a ACK) retries that have been sent by the user agent.")
_CSipStatsRetryPracks_Type = Counter32
_CSipStatsRetryPracks_Object = MibScalar
cSipStatsRetryPracks = _CSipStatsRetryPracks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 6),
    _CSipStatsRetryPracks_Type()
)
cSipStatsRetryPracks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryPracks.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryPracks.setDescription("This object reflects the total number of PRovisional ACKnowledgement retries sent by the user agent since system startup.")
_CSipStatsRetryComets_Type = Counter32
_CSipStatsRetryComets_Object = MibScalar
cSipStatsRetryComets = _CSipStatsRetryComets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 7),
    _CSipStatsRetryComets_Type()
)
cSipStatsRetryComets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryComets.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryComets.setDescription("This object reflects the total number of COndition MET retries sent by the user agent since system startup.")
_CSipStatsRetryReliable1xxRsps_Type = Counter32
_CSipStatsRetryReliable1xxRsps_Object = MibScalar
cSipStatsRetryReliable1xxRsps = _CSipStatsRetryReliable1xxRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 8),
    _CSipStatsRetryReliable1xxRsps_Type()
)
cSipStatsRetryReliable1xxRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryReliable1xxRsps.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryReliable1xxRsps.setDescription("This object reflects the total number of Reliable 1xx Response retries sent by the user agent since system startup.")
_CSipStatsRetryNotifys_Type = Counter32
_CSipStatsRetryNotifys_Object = MibScalar
cSipStatsRetryNotifys = _CSipStatsRetryNotifys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 9),
    _CSipStatsRetryNotifys_Type()
)
cSipStatsRetryNotifys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryNotifys.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryNotifys.setDescription("This object reflects the total number of Notify retries that have been sent by the user agent since system startup.")
_CSipStatsRetryRefers_Type = Counter32
_CSipStatsRetryRefers_Object = MibScalar
cSipStatsRetryRefers = _CSipStatsRetryRefers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 10),
    _CSipStatsRetryRefers_Type()
)
cSipStatsRetryRefers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryRefers.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryRefers.setDescription("This object reflects the total number of Refer retries that have been sent by the user agent since system startup.")
_CSipStatsRetryInfo_Type = Counter32
_CSipStatsRetryInfo_Object = MibScalar
cSipStatsRetryInfo = _CSipStatsRetryInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 11),
    _CSipStatsRetryInfo_Type()
)
cSipStatsRetryInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryInfo.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryInfo.setDescription("This object reflects the total number of Info retries that have been sent by the user agent since system startup.")
_CSipStatsRetrySubscribe_Type = Counter32
_CSipStatsRetrySubscribe_Object = MibScalar
cSipStatsRetrySubscribe = _CSipStatsRetrySubscribe_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 12),
    _CSipStatsRetrySubscribe_Type()
)
cSipStatsRetrySubscribe.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetrySubscribe.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetrySubscribe.setDescription("This object reflects the total number of Subscribe retries that have been sent by the user agent since system startup.")
_CSipStatsRetryOptions_Type = Counter32
_CSipStatsRetryOptions_Object = MibScalar
cSipStatsRetryOptions = _CSipStatsRetryOptions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 8, 13),
    _CSipStatsRetryOptions_Type()
)
cSipStatsRetryOptions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsRetryOptions.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsRetryOptions.setDescription("This object reflects the total number of Options retries that have been sent by the user agent since system startup.")
_CSipStatsMisc_ObjectIdentity = ObjectIdentity
cSipStatsMisc = _CSipStatsMisc_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 9)
)
_CSipStatsMisc3xxMappedTo4xxRsps_Type = Counter32
_CSipStatsMisc3xxMappedTo4xxRsps_Object = MibScalar
cSipStatsMisc3xxMappedTo4xxRsps = _CSipStatsMisc3xxMappedTo4xxRsps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 9, 1),
    _CSipStatsMisc3xxMappedTo4xxRsps_Type()
)
cSipStatsMisc3xxMappedTo4xxRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsMisc3xxMappedTo4xxRsps.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsMisc3xxMappedTo4xxRsps.setDescription("This object reflects the total number of incoming Redirect (3xx) response messages that have been mapped to Client Error (4xx) response messages.")
_CSipStatsConnection_ObjectIdentity = ObjectIdentity
cSipStatsConnection = _CSipStatsConnection_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10)
)
_CSipStatsConnTCPSendFailures_Type = Counter32
_CSipStatsConnTCPSendFailures_Object = MibScalar
cSipStatsConnTCPSendFailures = _CSipStatsConnTCPSendFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 1),
    _CSipStatsConnTCPSendFailures_Type()
)
cSipStatsConnTCPSendFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnTCPSendFailures.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnTCPSendFailures.setDescription("This object reflects the total number of TCP send failures since system startup.")
_CSipStatsConnUDPSendFailures_Type = Counter32
_CSipStatsConnUDPSendFailures_Object = MibScalar
cSipStatsConnUDPSendFailures = _CSipStatsConnUDPSendFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 2),
    _CSipStatsConnUDPSendFailures_Type()
)
cSipStatsConnUDPSendFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnUDPSendFailures.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnUDPSendFailures.setDescription("This object reflects the total number of UDP send failures since system startup.")
_CSipStatsConnTCPRemoteClosures_Type = Counter32
_CSipStatsConnTCPRemoteClosures_Object = MibScalar
cSipStatsConnTCPRemoteClosures = _CSipStatsConnTCPRemoteClosures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 3),
    _CSipStatsConnTCPRemoteClosures_Type()
)
cSipStatsConnTCPRemoteClosures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnTCPRemoteClosures.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnTCPRemoteClosures.setDescription("This object reflects the total number of Remote Closures for TCP since system startup.")
_CSipStatsConnUDPCreateFailures_Type = Counter32
_CSipStatsConnUDPCreateFailures_Object = MibScalar
cSipStatsConnUDPCreateFailures = _CSipStatsConnUDPCreateFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 4),
    _CSipStatsConnUDPCreateFailures_Type()
)
cSipStatsConnUDPCreateFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnUDPCreateFailures.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnUDPCreateFailures.setDescription("This object reflects the total number of connection create failures for UDP since system startup.")
_CSipStatsConnTCPCreateFailures_Type = Counter32
_CSipStatsConnTCPCreateFailures_Object = MibScalar
cSipStatsConnTCPCreateFailures = _CSipStatsConnTCPCreateFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 5),
    _CSipStatsConnTCPCreateFailures_Type()
)
cSipStatsConnTCPCreateFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnTCPCreateFailures.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnTCPCreateFailures.setDescription("This object reflects the total number of connection create failures for TCP since system startup.")
_CSipStatsConnUDPInactiveTimeouts_Type = Counter32
_CSipStatsConnUDPInactiveTimeouts_Object = MibScalar
cSipStatsConnUDPInactiveTimeouts = _CSipStatsConnUDPInactiveTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 6),
    _CSipStatsConnUDPInactiveTimeouts_Type()
)
cSipStatsConnUDPInactiveTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnUDPInactiveTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnUDPInactiveTimeouts.setDescription("This object reflects the total number of UDP connections that timed out due to inactivity since system startup.")
_CSipStatsConnTCPInactiveTimeouts_Type = Counter32
_CSipStatsConnTCPInactiveTimeouts_Object = MibScalar
cSipStatsConnTCPInactiveTimeouts = _CSipStatsConnTCPInactiveTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 7),
    _CSipStatsConnTCPInactiveTimeouts_Type()
)
cSipStatsConnTCPInactiveTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnTCPInactiveTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnTCPInactiveTimeouts.setDescription("This object reflects the total number of TCP connections that timed out due to inactivity since system startup.")
_CSipStatsActiveUDPConnections_Type = Gauge32
_CSipStatsActiveUDPConnections_Object = MibScalar
cSipStatsActiveUDPConnections = _CSipStatsActiveUDPConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 8),
    _CSipStatsActiveUDPConnections_Type()
)
cSipStatsActiveUDPConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsActiveUDPConnections.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsActiveUDPConnections.setDescription("This object reflects the total number of active UDP connections since system startup.")
_CSipStatsActiveTCPConnections_Type = Gauge32
_CSipStatsActiveTCPConnections_Object = MibScalar
cSipStatsActiveTCPConnections = _CSipStatsActiveTCPConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 9),
    _CSipStatsActiveTCPConnections_Type()
)
cSipStatsActiveTCPConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsActiveTCPConnections.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsActiveTCPConnections.setDescription("This object reflects the total number of active TCP connections since system startup.")
_CSipStatsActiveTLSConnections_Type = Gauge32
_CSipStatsActiveTLSConnections_Object = MibScalar
cSipStatsActiveTLSConnections = _CSipStatsActiveTLSConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 10),
    _CSipStatsActiveTLSConnections_Type()
)
cSipStatsActiveTLSConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsActiveTLSConnections.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsActiveTLSConnections.setDescription("This object reflects the total number of active TLS connections since system startup.")
_CSipStatsConnTLSCreateFailures_Type = Counter32
_CSipStatsConnTLSCreateFailures_Object = MibScalar
cSipStatsConnTLSCreateFailures = _CSipStatsConnTLSCreateFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 11),
    _CSipStatsConnTLSCreateFailures_Type()
)
cSipStatsConnTLSCreateFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnTLSCreateFailures.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnTLSCreateFailures.setDescription("This object reflects the total number of connection create failures for TLS since system startup.")
_CSipStatsConnTLSSendFailures_Type = Counter32
_CSipStatsConnTLSSendFailures_Object = MibScalar
cSipStatsConnTLSSendFailures = _CSipStatsConnTLSSendFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 12),
    _CSipStatsConnTLSSendFailures_Type()
)
cSipStatsConnTLSSendFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnTLSSendFailures.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnTLSSendFailures.setDescription("This object reflects the total number of TLS send failures since system startup.")
_CSipStatsConnTLSInactiveTimeouts_Type = Counter32
_CSipStatsConnTLSInactiveTimeouts_Object = MibScalar
cSipStatsConnTLSInactiveTimeouts = _CSipStatsConnTLSInactiveTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 13),
    _CSipStatsConnTLSInactiveTimeouts_Type()
)
cSipStatsConnTLSInactiveTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnTLSInactiveTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnTLSInactiveTimeouts.setDescription("This object reflects the total number of TLS connections that timed out due to inactivity since system startup.")
_CSipStatsConnTLSRemoteClosures_Type = Counter32
_CSipStatsConnTLSRemoteClosures_Object = MibScalar
cSipStatsConnTLSRemoteClosures = _CSipStatsConnTLSRemoteClosures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 1, 2, 10, 14),
    _CSipStatsConnTLSRemoteClosures_Type()
)
cSipStatsConnTLSRemoteClosures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSipStatsConnTLSRemoteClosures.setStatus("current")
if mibBuilder.loadTexts:
    cSipStatsConnTLSRemoteClosures.setDescription("This object reflects the total number of TLS connections that timed out due to inactivity since system startup.")
_CiscoSipUaMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoSipUaMIBNotificationPrefix = _CiscoSipUaMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 2)
)
if mibBuilder.loadTexts:
    ciscoSipUaMIBNotificationPrefix.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipUaMIBNotificationPrefix.setDescription("Old style notification prefixing. Being replaced by ciscoSipUaMIBNotifs.")
_CiscoSipUaMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoSipUaMIBNotifications = _CiscoSipUaMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 2, 0)
)
if mibBuilder.loadTexts:
    ciscoSipUaMIBNotifications.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipUaMIBNotifications.setDescription("Old style notification prefixing. Being replaced by ciscoSipUaMIBNotifs.")
_CiscoSipUaMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSipUaMIBConformance = _CiscoSipUaMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3)
)
_CiscoSipUaMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSipUaMIBCompliances = _CiscoSipUaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 1)
)
_CiscoSipUaMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSipUaMIBGroups = _CiscoSipUaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2)
)

# Managed Objects groups

ciscoSipBaseConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 1)
)
ciscoSipBaseConfigGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgUserLocationServerAddr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgVersion"))
)
if mibBuilder.loadTexts:
    ciscoSipBaseConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipBaseConfigGroup.setDescription("A collection of objects providing basic SIP User Agent configuration.")

ciscoSipTimerConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 2)
)
ciscoSipTimerConfigGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgTimerTrying"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerExpires"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerConnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerDisconnect"))
)
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroup.setDescription("A collection of objects providing basic SIP User Agent timer configuration.")

ciscoSipRetryConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 3)
)
ciscoSipRetryConfigGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgRetryInvite"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryBye"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryCancel"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryRegister"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryResponse"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroup.setDescription("A collection of objects providing basic SIP User Agent retry configuration.")

ciscoSipStatsInfoStatusCodesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 4)
)
ciscoSipStatsInfoStatusCodesGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsInfoTryingIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoTryingOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoRingingIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoRingingOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoForwardedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoForwardedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoQueuedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoQueuedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoSessionProgIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsInfoSessionProgOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsInfoStatusCodesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatsInfoStatusCodesGroup.setDescription("A collection of objects providing basic SIP User Agent Informational status code response messages statistics.")

ciscoSipStatsSuccessStatusCodesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 5)
)
ciscoSipStatsSuccessStatusCodesGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsSuccessOkIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsSuccessOkOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsSuccessStatusCodesGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipStatsSuccessStatusCodesGroup.setDescription("A collection of objects providing basic SIP User Agent Success status code response messages statistics.")

ciscoSipStatsRedirStatusCodesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 6)
)
ciscoSipStatsRedirStatusCodesGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRedirMultipleChoices"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirMovedPerms"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirMovedTemps"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirSeeOthers"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirUseProxys"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirAltServices"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsRedirStatusCodesGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoSipStatsRedirStatusCodesGroup.setDescription("A collection of objects providing basic SIP User Agent Redirection status code response messages statistics.")

ciscoSipStatsClientStatusCodesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 7)
)
ciscoSipStatsClientStatusCodesGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLengthRequiredIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLengthRequiredOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroup.setDescription("A collection of objects providing basic SIP User Agent Client Error status code response messages statistics.")

ciscoSipStatsServerStatusCodesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 8)
)
ciscoSipStatsServerStatusCodesGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsServerIntErrorIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerIntErrorOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerNotImplementedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerNotImplementedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerBadGatewayIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerBadGatewayOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerServiceUnavailIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerServiceUnavailOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerGatewayTimeoutIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerGatewayTimeoutOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerBadSipVersionIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerBadSipVersionOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsServerStatusCodesGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipStatsServerStatusCodesGroup.setDescription("A collection of objects providing basic SIP User Agent Server Error status code response messages statistics.")

ciscoSipStatsGlobalStatusCodesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 9)
)
ciscoSipStatsGlobalStatusCodesGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsGlobalBusyEverywhereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsGlobalBusyEverywhereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsGlobalDeclineIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsGlobalDeclineOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsGlobalNotAnywhereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsGlobalNotAnywhereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsGlobalNotAcceptableIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsGlobalNotAcceptableOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsGlobalStatusCodesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatsGlobalStatusCodesGroup.setDescription("A collection of objects providing basic SIP User Agent Global Failure status code response messages statistics.")

ciscoSipTrafficStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 10)
)
ciscoSipTrafficStatsGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsTrafficInviteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficInviteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficAckIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficAckOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficByeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficByeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCancelIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCancelOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficOptionsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficOptionsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficRegisterIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficRegisterOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipTrafficStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipTrafficStatsGroup.setDescription("A collection of objects providing basic SIP User Agent inbound and outbound traffic statistics.")

ciscoSipRetryStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 11)
)
ciscoSipRetryStatsGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRetryInvites"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryByes"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryCancels"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRegisters"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryResponses"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroup.setDescription("A collection of objects providing basic SIP User Agent retry statistics.")

ciscoSipBaseConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 12)
)
ciscoSipBaseConfigGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgUserLocationServerAddr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgVersion"),
        ("CISCO-SIP-UA-MIB", "cSipCfgMaxForwards"))
)
if mibBuilder.loadTexts:
    ciscoSipBaseConfigGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipBaseConfigGroupRev1.setDescription("A collection of objects providing basic SIP User Agent configuration.")

ciscoSipTimerConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 13)
)
ciscoSipTimerConfigGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgTimerTrying"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerExpires"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerConnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerDisconnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerReliableRsp"))
)
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev1.setDescription("A collection of objects providing basic SIP User Agent timer configuration.")

ciscoSipRetryConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 14)
)
ciscoSipRetryConfigGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgRetryInvite"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryBye"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryCancel"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryRegister"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryResponse"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryReliableRsp"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroupRev1.setDescription("A collection of objects providing basic SIP User Agent retry configuration.")

ciscoSipTrafficStatsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 15)
)
ciscoSipTrafficStatsGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsTrafficInviteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficInviteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficAckIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficAckOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficByeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficByeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCancelIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCancelOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficOptionsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficOptionsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficRegisterIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficRegisterOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCometIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCometOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficPrackIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficPrackOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipTrafficStatsGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipTrafficStatsGroupRev1.setDescription("A collection of objects providing basic SIP User Agent inbound and outbound traffic statistics.")

ciscoSipStatsServerStatusCodesGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 16)
)
ciscoSipStatsServerStatusCodesGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsServerIntErrorIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerIntErrorOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerNotImplementedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerNotImplementedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerBadGatewayIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerBadGatewayOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerServiceUnavailIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerServiceUnavailOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerGatewayTimeoutIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerGatewayTimeoutOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerBadSipVersionIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerBadSipVersionOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerPrecondFailureIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsServerPrecondFailureOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsServerStatusCodesGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatsServerStatusCodesGroupRev1.setDescription("A collection of objects providing basic SIP User Agent Server Error status code response messages statistics.")

ciscoSipRetryStatsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 17)
)
ciscoSipRetryStatsGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRetryInvites"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryByes"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryCancels"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRegisters"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryResponses"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryPracks"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryComets"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryReliable1xxRsps"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev1.setDescription("A collection of objects providing basic SIP User Agent retry statistics.")

ciscoSipStatsClientStatusCodesGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 18)
)
ciscoSipStatsClientStatusCodesGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLengthRequiredIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLengthRequiredOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTermIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTermOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoAcceptHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoAcceptHereOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroupRev1.setDescription("A collection of objects providing basic SIP User Agent Client Error status code response messages statistics.")

ciscoSipCfgPeerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 19)
)
ciscoSipCfgPeerGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgPeerOutSessionTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerReliable1xxRspStr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerReliable1xxRspHdr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerUrlType"),
        ("CISCO-SIP-UA-MIB", "cSipCfgOutSessionTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgReliable1xxRspStr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgReliable1xxRspHdr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgUrlType"))
)
if mibBuilder.loadTexts:
    ciscoSipCfgPeerGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipCfgPeerGroup.setDescription("A collection of objects providing SIP related configuration of Dial Peers.")

ciscoSipBaseConfigGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 20)
)
ciscoSipBaseConfigGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgUserLocationServerAddr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgVersion"),
        ("CISCO-SIP-UA-MIB", "cSipCfgMaxForwards"),
        ("CISCO-SIP-UA-MIB", "cSipCfgBindSrcAddrInterface"),
        ("CISCO-SIP-UA-MIB", "cSipCfgBindSrcAddrScope"),
        ("CISCO-SIP-UA-MIB", "cSipCfgDnsSrvQueryStringFormat"))
)
if mibBuilder.loadTexts:
    ciscoSipBaseConfigGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipBaseConfigGroupRev2.setDescription("A collection of objects providing basic SIP User Agent configuration.")

ciscoSipStatusCauseMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 21)
)
ciscoSipStatusCauseMapGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgPstnCause"),
        ("CISCO-SIP-UA-MIB", "cSipCfgStatusCauseStoreStatus"),
        ("CISCO-SIP-UA-MIB", "cSipCfgStatusCode"),
        ("CISCO-SIP-UA-MIB", "cSipCfgCauseStatusStoreStatus"))
)
if mibBuilder.loadTexts:
    ciscoSipStatusCauseMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatusCauseMapGroup.setDescription("A collection of objects providing SIP status code to PSTN cause code mapping configuration.")

ciscoSipTrafficStatsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 22)
)
ciscoSipTrafficStatsGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsTrafficInviteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficInviteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficAckIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficAckOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficByeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficByeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCancelIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCancelOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficOptionsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficOptionsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficRegisterIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficRegisterOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCometIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCometOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficPrackIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficPrackOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficReferIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficReferOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficNotifyIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficNotifyOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficInfoIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficInfoOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficSubscribeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficSubscribeOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipTrafficStatsGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipTrafficStatsGroupRev2.setDescription("A collection of objects providing basic SIP User Agent inbound and outbound traffic statistics.")

ciscoSipStatsSuccessStatusCodesGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 23)
)
ciscoSipStatsSuccessStatusCodesGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsSuccessOkIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsSuccessOkOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsSuccessAcceptedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsSuccessAcceptedOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsSuccessStatusCodesGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipStatsSuccessStatusCodesGroupRev1.setDescription("A collection of objects providing basic SIP User Agent Success status code response messages statistics.")

ciscoSipTimerConfigGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 24)
)
ciscoSipTimerConfigGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgTimerTrying"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerExpires"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerConnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerDisconnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerReliableRsp"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerNotify"))
)
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev2.setDescription("A collection of objects providing basic SIP User Agent timer configuration.")

ciscoSipRetryConfigGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 25)
)
ciscoSipRetryConfigGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgRetryInvite"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryBye"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryCancel"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryRegister"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryResponse"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryReliableRsp"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryNotify"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroupRev2.setDescription("A collection of objects providing basic SIP User Agent retry configuration.")

ciscoSipRetryStatsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 26)
)
ciscoSipRetryStatsGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRetryInvites"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryByes"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryCancels"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRegisters"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryResponses"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryPracks"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryComets"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryReliable1xxRsps"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryNotifys"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev2.setDescription("A collection of objects providing basic SIP User Agent retry statistics.")

ciscoSipCfgAaaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 27)
)
ciscoSipCfgAaaGroup.setObjects(
    ("CISCO-SIP-UA-MIB", "cSipCfgAaaUsername")
)
if mibBuilder.loadTexts:
    ciscoSipCfgAaaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipCfgAaaGroup.setDescription("A collection of objects providing SIP related configuration for AAA.")

ciscoSipStatsClientStatusCodesGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 28)
)
ciscoSipStatsClientStatusCodesGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTermIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTermOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoAcceptHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoAcceptHereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadEventIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadEventOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroupRev2.setDescription("A collection of objects providing basic SIP User Agent Client Error status code response messages statistics.")

ciscoSipStatsRedirStatusCodesGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 29)
)
ciscoSipStatsRedirStatusCodesGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRedirMultipleChoices"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirMovedPerms"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirMovedTemps"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirUseProxys"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirAltServices"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsRedirStatusCodesGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipStatsRedirStatusCodesGroupRev1.setDescription("A collection of objects providing basic SIP User Agent Redirection status code response messages statistics.")

ciscoSipTimerConfigGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 30)
)
ciscoSipTimerConfigGroupRev3.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgTimerTrying"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerExpires"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerConnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerDisconnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerReliableRsp"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerNotify"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerRefer"))
)
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev3.setDescription("A collection of objects providing basic SIP User Agent timer configuration.")

ciscoSipRetryConfigGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 31)
)
ciscoSipRetryConfigGroupRev3.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgRetryInvite"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryBye"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryCancel"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryRegister"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryResponse"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryReliableRsp"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryNotify"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryRefer"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroupRev3.setDescription("A collection of objects providing basic SIP User Agent retry configuration.")

ciscoSipRetryStatsGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 32)
)
ciscoSipRetryStatsGroupRev3.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRetryInvites"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryByes"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryCancels"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRegisters"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryResponses"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryPracks"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryComets"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryReliable1xxRsps"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryNotifys"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRefers"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev3.setDescription("A collection of objects providing basic SIP User Agent retry statistics.")

ciscoSipStatsSuccessStatusCodesGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 33)
)
ciscoSipStatsSuccessStatusCodesGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsSuccessAcceptedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsSuccessAcceptedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsSuccessOkInbounds"),
        ("CISCO-SIP-UA-MIB", "cSipStatsSuccessOkOutbounds"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsSuccessStatusCodesGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatsSuccessStatusCodesGroupRev2.setDescription("A collection of objects providing basic SIP User Agent Success status code response messages statistics.")

ciscoSipBaseConfigGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 34)
)
ciscoSipBaseConfigGroupRev3.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgUserLocationServerAddr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgVersion"))
)
if mibBuilder.loadTexts:
    ciscoSipBaseConfigGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipBaseConfigGroupRev3.setDescription("A collection of objects providing basic SIP User Agent configuration.")

ciscoSipStatsClientStatusCodesGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 35)
)
ciscoSipStatsClientStatusCodesGroupRev3.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTermIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTermOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoAcceptHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoAcceptHereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadEventIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadEventOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientSTTooSmallIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientSTTooSmallOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroupRev3.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroupRev3.setDescription("A collection of objects providing basic SIP User Agent Client Error status code response messages statistics.")

ciscoSipStatsMiscGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 36)
)
ciscoSipStatsMiscGroup.setObjects(
    ("CISCO-SIP-UA-MIB", "cSipStatsMisc3xxMappedTo4xxRsps")
)
if mibBuilder.loadTexts:
    ciscoSipStatsMiscGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatsMiscGroup.setDescription("A collection of objects providing miscellaneous SIP User Agent statistics.")

ciscoSipBaseIOSConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 37)
)
ciscoSipBaseIOSConfigGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgMaxForwards"),
        ("CISCO-SIP-UA-MIB", "cSipCfgBindSrcAddrInterface"),
        ("CISCO-SIP-UA-MIB", "cSipCfgBindSrcAddrScope"),
        ("CISCO-SIP-UA-MIB", "cSipCfgDnsSrvQueryStringFormat"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRedirectionDisabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerSessionTimer"),
        ("CISCO-SIP-UA-MIB", "cSipCfgEarlyMediaCutThruDisabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSymNatEnabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSymNatDirectionRole"))
)
if mibBuilder.loadTexts:
    ciscoSipBaseIOSConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipBaseIOSConfigGroup.setDescription("A collection of objects providing basic SIP User Agent configuration for SIP user agents in IOS.")

ciscoSipTrafficStatsGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 38)
)
ciscoSipTrafficStatsGroupRev3.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsTrafficInviteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficInviteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficAckIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficAckOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficByeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficByeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCancelIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCancelOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficOptionsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficOptionsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficRegisterIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficRegisterOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCometIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficCometOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficPrackIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficPrackOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficReferIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficReferOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficNotifyIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficNotifyOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficInfoIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficInfoOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficSubscribeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficSubscribeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficUpdateIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsTrafficUpdateOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipTrafficStatsGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipTrafficStatsGroupRev3.setDescription("A collection of objects providing basic SIP User Agent inbound and outbound traffic statistics.")

ciscoSipStatsRedirStatusCodesGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 39)
)
ciscoSipStatsRedirStatusCodesGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRedirMultipleChoices"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirMovedPerms"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirUseProxys"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirAltServices"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirMovedTempsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRedirMovedTempsOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsRedirStatusCodesGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatsRedirStatusCodesGroupRev2.setDescription("A collection of objects providing basic SIP User Agent Redirection status code response messages statistics.")

ciscoSipTimerConfigGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 40)
)
ciscoSipTimerConfigGroupRev4.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgTimerTrying"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerExpires"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerConnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerDisconnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerReliableRsp"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerNotify"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerRefer"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerHold"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerInfo"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerConnectionAging"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerBufferInvite"))
)
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev4.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev4.setDescription("A collection of objects providing basic SIP User Agent timer configuration.")

ciscoSipRetryStatsGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 41)
)
ciscoSipRetryStatsGroupRev4.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRetryInvites"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryByes"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryCancels"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRegisters"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryResponses"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryPracks"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryComets"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryReliable1xxRsps"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryNotifys"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRefers"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryInfo"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetrySubscribe"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev4.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev4.setDescription("A collection of objects providing basic SIP User Agent retry statistics.")

ciscoSipBaseIOSConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 42)
)
ciscoSipBaseIOSConfigGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgMaximumForwards"),
        ("CISCO-SIP-UA-MIB", "cSipCfgDnsSrvQueryStringFormat"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRedirectionDisabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerSessionTimer"),
        ("CISCO-SIP-UA-MIB", "cSipCfgEarlyMediaCutThruDisabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSymNatEnabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSymNatDirectionRole"),
        ("CISCO-SIP-UA-MIB", "cSipCfgBindSourceAddrInterface"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSuspendResumeEnabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgOfferCallHold"),
        ("CISCO-SIP-UA-MIB", "cSipCfgReasonHeaderOveride"))
)
if mibBuilder.loadTexts:
    ciscoSipBaseIOSConfigGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipBaseIOSConfigGroupRev1.setDescription("A collection of objects providing basic SIP User Agent configuration for SIP user agents in IOS.")

ciscoSipStatsClientStatusCodesGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 43)
)
ciscoSipStatsClientStatusCodesGroupRev4.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadRequestOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientUnauthorizedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientPaymentReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientForbiddenOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotFoundOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientMethNotAllowedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNotAcceptableOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientProxyAuthReqdOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTimeoutOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientConflictOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientGoneOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqEntTooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqURITooLargeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoSupMediaTypeOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadExtensionOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTempNotAvailOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientCallLegNoExistOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientLoopDetectedOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientTooManyHopsOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAddrIncompleteOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientAmbiguousOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBusyHereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTermIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqTermOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoAcceptHereIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientNoAcceptHereOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadEventIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientBadEventOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientSTTooSmallIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientSTTooSmallOuts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqPendingIns"),
        ("CISCO-SIP-UA-MIB", "cSipStatsClientReqPendingOuts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroupRev4.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatsClientStatusCodesGroupRev4.setDescription("A collection of objects providing basic SIP User Agent Client Error status code response messages statistics.")

ciscoSipRetryConfigGroupRev4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 44)
)
ciscoSipRetryConfigGroupRev4.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgRetryInvite"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryBye"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryCancel"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryRegister"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryResponse"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryReliableRsp"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryNotify"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryRefer"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryInfo"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetrySubscribe"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroupRev4.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipRetryConfigGroupRev4.setDescription("A collection of objects providing basic SIP User Agent retry configuration.")

ciscoSipCfgPeerGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 45)
)
ciscoSipCfgPeerGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgPeerOutSessionTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerReliable1xxRspStr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerReliable1xxRspHdr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerUrlType"),
        ("CISCO-SIP-UA-MIB", "cSipCfgOutSessionTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgReliable1xxRspStr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgReliable1xxRspHdr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgUrlType"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerSwitchTransEnabled"))
)
if mibBuilder.loadTexts:
    ciscoSipCfgPeerGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipCfgPeerGroupRev1.setDescription("A collection of objects providing SIP related configuration of Dial Peers.")

ciscoSipCfgVoiceServiceVoipGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 46)
)
ciscoSipCfgVoiceServiceVoipGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgHeaderPassingEnabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgMaxSubscriptionAccept"),
        ("CISCO-SIP-UA-MIB", "cSipCfgMaxSubscriptionOriginate"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSwitchTransportEnabled"))
)
if mibBuilder.loadTexts:
    ciscoSipCfgVoiceServiceVoipGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipCfgVoiceServiceVoipGroup.setDescription("A collection of objects providing SIP related configuration of Voice Service VoIP.")

ciscoSipStatsConnectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 47)
)
ciscoSipStatsConnectionGroup.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsConnTCPSendFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnUDPSendFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTCPRemoteClosures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnUDPCreateFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTCPCreateFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnUDPInactiveTimeouts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTCPInactiveTimeouts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsActiveUDPConnections"),
        ("CISCO-SIP-UA-MIB", "cSipStatsActiveTCPConnections"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsConnectionGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSipStatsConnectionGroup.setDescription("A collection of objects providing basic SIP User Agent Transport Connection statistics.")

ciscoSipCfgPeerGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 48)
)
ciscoSipCfgPeerGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgPeerOutSessionTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerReliable1xxRspStr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerReliable1xxRspHdr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerUrlType"),
        ("CISCO-SIP-UA-MIB", "cSipCfgOutSessionTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgReliable1xxRspStr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgReliable1xxRspHdr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgUrlType"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerSwitchTransEnabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerAssertedID"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerAsymmetricPayload"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerLocalHost"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerResourcePriorityMode"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerResourcePriorityName"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerE911"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerOptionsPingType"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerOptionsPingInt"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerPrivacy"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerClidStrip"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerClidNetpr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPeerClidSubName"),
        ("CISCO-SIP-UA-MIB", "cSipCfgAssertedID"),
        ("CISCO-SIP-UA-MIB", "cSipCfgAsymmetricPayload"),
        ("CISCO-SIP-UA-MIB", "cSipCfgLocalHost"),
        ("CISCO-SIP-UA-MIB", "cSipCfgE911"),
        ("CISCO-SIP-UA-MIB", "cSipCfgOptionsPingInt"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPrivacy"),
        ("CISCO-SIP-UA-MIB", "cSipCfgClidStrip"),
        ("CISCO-SIP-UA-MIB", "cSipCfgClidNetpr"),
        ("CISCO-SIP-UA-MIB", "cSipCfgClidSubName"))
)
if mibBuilder.loadTexts:
    ciscoSipCfgPeerGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipCfgPeerGroupRev2.setDescription("A collection of objects providing SIP related configuration of Dial Peers.")

ciscoSipBaseIOSConfigGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 49)
)
ciscoSipBaseIOSConfigGroupRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgMaximumForwards"),
        ("CISCO-SIP-UA-MIB", "cSipCfgDnsSrvQueryStringFormat"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRedirectionDisabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerSessionTimer"),
        ("CISCO-SIP-UA-MIB", "cSipCfgEarlyMediaCutThruDisabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSymNatEnabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSymNatDirectionRole"),
        ("CISCO-SIP-UA-MIB", "cSipCfgBindSourceAddrInterface"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSuspendResumeEnabled"),
        ("CISCO-SIP-UA-MIB", "cSipCfgOfferCallHold"),
        ("CISCO-SIP-UA-MIB", "cSipCfgReasonHeaderOveride"),
        ("CISCO-SIP-UA-MIB", "cSipCfgKeepalivePrimaryTarget"),
        ("CISCO-SIP-UA-MIB", "cSipCfgKeepalivePrimaryTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgKeepaliveSecondaryTarget"),
        ("CISCO-SIP-UA-MIB", "cSipCfgKeepaliveSecondaryTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPermitHost"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPrimaryRegistrarServer"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPrimaryRegistrarScheme"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPrimaryRegistrarExpires"),
        ("CISCO-SIP-UA-MIB", "cSipCfgPrimaryRegistrarTransport"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSecondaryRegistrarServer"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSecondaryRegistrarScheme"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSecondaryRegistrarExpires"),
        ("CISCO-SIP-UA-MIB", "cSipCfgSecondaryRegistrarTransport"))
)
if mibBuilder.loadTexts:
    ciscoSipBaseIOSConfigGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipBaseIOSConfigGroupRev2.setDescription("A collection of objects providing basic SIP User Agent configuration for SIP user agents in IOS.")

ciscoSipTimerConfigGroupRev5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 50)
)
ciscoSipTimerConfigGroupRev5.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipCfgTimerTrying"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerExpires"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerConnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerDisconnect"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerPrack"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerComet"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerReliableRsp"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerNotify"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerRefer"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerHold"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerInfo"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerConnectionAging"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerBufferInvite"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerOptions"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerkeepaliveActive"),
        ("CISCO-SIP-UA-MIB", "cSipCfgTimerKeepaliveDown"))
)
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev5.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipTimerConfigGroupRev5.setDescription("A collection of objects providing basic SIP User Agent timer configuration.")

ciscoSipRetryStatsGroupRev5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 51)
)
ciscoSipRetryStatsGroupRev5.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsRetryInvites"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryByes"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryCancels"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRegisters"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryResponses"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryPracks"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryComets"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryReliable1xxRsps"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryNotifys"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryRefers"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetryInfo"),
        ("CISCO-SIP-UA-MIB", "cSipStatsRetrySubscribe"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryOptions"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryKeepaliveDown"),
        ("CISCO-SIP-UA-MIB", "cSipCfgRetryKeepaliveActive"))
)
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev5.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipRetryStatsGroupRev5.setDescription("A collection of objects providing basic SIP User Agent retry statistics.")

ciscoSipStatsConnectionGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 2, 52)
)
ciscoSipStatsConnectionGroupRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "cSipStatsConnTCPSendFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnUDPSendFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTCPRemoteClosures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnUDPCreateFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTCPCreateFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnUDPInactiveTimeouts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTCPInactiveTimeouts"),
        ("CISCO-SIP-UA-MIB", "cSipStatsActiveUDPConnections"),
        ("CISCO-SIP-UA-MIB", "cSipStatsActiveTCPConnections"),
        ("CISCO-SIP-UA-MIB", "cSipStatsActiveTLSConnections"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTLSSendFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTLSRemoteClosures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTLSCreateFailures"),
        ("CISCO-SIP-UA-MIB", "cSipStatsConnTLSInactiveTimeouts"))
)
if mibBuilder.loadTexts:
    ciscoSipStatsConnectionGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSipStatsConnectionGroupRev1.setDescription("A collection of objects providing basic SIP User Agent Transport Connection statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSipCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 1, 1)
)
ciscoSipCompliance.setObjects(
      *(("CISCO-SIP-UA-MIB", "ciscoSipBaseConfigGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsInfoStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsSuccessStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsGlobalStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTrafficStatsGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTimerConfigGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryConfigGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryStatsGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsRedirStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsClientStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsServerStatusCodesGroup"))
)
if mibBuilder.loadTexts:
    ciscoSipCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoSipCompliance.setDescription("The compliance statement for SIP user agent entities.")

ciscoSipComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 1, 2)
)
ciscoSipComplianceRev1.setObjects(
      *(("CISCO-SIP-UA-MIB", "ciscoSipBaseConfigGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsInfoStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsSuccessStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsGlobalStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTrafficStatsGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTimerConfigGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryConfigGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryStatsGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsRedirStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsClientStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsServerStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgPeerGroup"))
)
if mibBuilder.loadTexts:
    ciscoSipComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoSipComplianceRev1.setDescription("The compliance statement for SIP user agent entities.")

ciscoSipComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 1, 3)
)
ciscoSipComplianceRev2.setObjects(
      *(("CISCO-SIP-UA-MIB", "ciscoSipBaseConfigGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsInfoStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsSuccessStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsGlobalStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTrafficStatsGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTimerConfigGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryConfigGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryStatsGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsRedirStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsClientStatusCodesGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsServerStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgPeerGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgAaaGroup"))
)
if mibBuilder.loadTexts:
    ciscoSipComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSipComplianceRev2.setDescription("The compliance statement for SIP user agent entities.")

ciscoSipComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 1, 4)
)
ciscoSipComplianceRev3.setObjects(
      *(("CISCO-SIP-UA-MIB", "ciscoSipBaseConfigGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsInfoStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsSuccessStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsGlobalStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTrafficStatsGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTimerConfigGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryConfigGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryStatsGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsRedirStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsClientStatusCodesGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsServerStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgPeerGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgAaaGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatusCauseMapGroup"))
)
if mibBuilder.loadTexts:
    ciscoSipComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSipComplianceRev3.setDescription("The compliance statement for SIP user agent entities.")

ciscoSipComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 1, 5)
)
ciscoSipComplianceRev4.setObjects(
      *(("CISCO-SIP-UA-MIB", "ciscoSipBaseConfigGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsInfoStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsSuccessStatusCodesGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsGlobalStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTrafficStatsGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTimerConfigGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryConfigGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryStatsGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsRedirStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsClientStatusCodesGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsServerStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgPeerGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgAaaGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatusCauseMapGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsMiscGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipBaseIOSConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoSipComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSipComplianceRev4.setDescription("The compliance statement for SIP user agent entities.")

ciscoSipComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 1, 6)
)
ciscoSipComplianceRev5.setObjects(
      *(("CISCO-SIP-UA-MIB", "ciscoSipBaseConfigGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsInfoStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsSuccessStatusCodesGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsGlobalStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTrafficStatsGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTimerConfigGroupRev4"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryConfigGroupRev4"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryStatsGroupRev4"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsRedirStatusCodesGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsClientStatusCodesGroupRev4"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsServerStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgPeerGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgAaaGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatusCauseMapGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsMiscGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipBaseIOSConfigGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgVoiceServiceVoipGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsConnectionGroup"))
)
if mibBuilder.loadTexts:
    ciscoSipComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSipComplianceRev5.setDescription("The compliance statement for SIP user agent entities.")

ciscoSipComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 152, 3, 1, 7)
)
ciscoSipComplianceRev6.setObjects(
      *(("CISCO-SIP-UA-MIB", "ciscoSipBaseConfigGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsInfoStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsSuccessStatusCodesGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsGlobalStatusCodesGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTrafficStatsGroupRev3"),
        ("CISCO-SIP-UA-MIB", "ciscoSipTimerConfigGroupRev5"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryConfigGroupRev5"),
        ("CISCO-SIP-UA-MIB", "ciscoSipRetryStatsGroupRev4"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsRedirStatusCodesGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsClientStatusCodesGroupRev4"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsServerStatusCodesGroupRev1"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgPeerGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgAaaGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatusCauseMapGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsMiscGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipBaseIOSConfigGroupRev2"),
        ("CISCO-SIP-UA-MIB", "ciscoSipCfgVoiceServiceVoipGroup"),
        ("CISCO-SIP-UA-MIB", "ciscoSipStatsConnectionGroup"))
)
if mibBuilder.loadTexts:
    ciscoSipComplianceRev6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSipComplianceRev6.setDescription("The compliance statement for SIP user agent entities.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SIP-UA-MIB",
    **{"CSipStatusCode": CSipStatusCode,
       "CSipMethodStr": CSipMethodStr,
       "ciscoSipUaMIB": ciscoSipUaMIB,
       "ciscoSipUaMIBNotifs": ciscoSipUaMIBNotifs,
       "ciscoSipUaMIBObjects": ciscoSipUaMIBObjects,
       "cSipCfg": cSipCfg,
       "cSipCfgBase": cSipCfgBase,
       "cSipCfgVersion": cSipCfgVersion,
       "cSipCfgTransport": cSipCfgTransport,
       "cSipCfgUserLocationServerAddr": cSipCfgUserLocationServerAddr,
       "cSipCfgMaxForwards": cSipCfgMaxForwards,
       "cSipCfgBindSrcAddrInterface": cSipCfgBindSrcAddrInterface,
       "cSipCfgBindSrcAddrScope": cSipCfgBindSrcAddrScope,
       "cSipCfgDnsSrvQueryStringFormat": cSipCfgDnsSrvQueryStringFormat,
       "cSipCfgRedirectionDisabled": cSipCfgRedirectionDisabled,
       "cSipCfgEarlyMediaTable": cSipCfgEarlyMediaTable,
       "cSipCfgEarlyMediaEntry": cSipCfgEarlyMediaEntry,
       "cSipCfgEarlyMediaStatusCodeIndex": cSipCfgEarlyMediaStatusCodeIndex,
       "cSipCfgEarlyMediaCutThruDisabled": cSipCfgEarlyMediaCutThruDisabled,
       "cSipCfgSymNatEnabled": cSipCfgSymNatEnabled,
       "cSipCfgSymNatDirectionRole": cSipCfgSymNatDirectionRole,
       "cSipCfgBindSourceAddrTable": cSipCfgBindSourceAddrTable,
       "cSipCfgBindSourceAddrEntry": cSipCfgBindSourceAddrEntry,
       "cSipCfgBindSourceAddrScope": cSipCfgBindSourceAddrScope,
       "cSipCfgBindSourceAddrInterface": cSipCfgBindSourceAddrInterface,
       "cSipCfgSuspendResumeEnabled": cSipCfgSuspendResumeEnabled,
       "cSipCfgOfferCallHold": cSipCfgOfferCallHold,
       "cSipCfgReasonHeaderOveride": cSipCfgReasonHeaderOveride,
       "cSipCfgMaximumForwards": cSipCfgMaximumForwards,
       "cSipCfgKeepalivePrimaryTarget": cSipCfgKeepalivePrimaryTarget,
       "cSipCfgKeepalivePrimaryTransport": cSipCfgKeepalivePrimaryTransport,
       "cSipCfgKeepaliveSecondaryTarget": cSipCfgKeepaliveSecondaryTarget,
       "cSipCfgKeepaliveSecondaryTransport": cSipCfgKeepaliveSecondaryTransport,
       "cSipCfgKeepaliveTrigger": cSipCfgKeepaliveTrigger,
       "cSipCfgPermitHost": cSipCfgPermitHost,
       "cSipCfgPrimaryRegistrarServer": cSipCfgPrimaryRegistrarServer,
       "cSipCfgPrimaryRegistrarScheme": cSipCfgPrimaryRegistrarScheme,
       "cSipCfgPrimaryRegistrarExpires": cSipCfgPrimaryRegistrarExpires,
       "cSipCfgPrimaryRegistrarTransport": cSipCfgPrimaryRegistrarTransport,
       "cSipCfgSecondaryRegistrarServer": cSipCfgSecondaryRegistrarServer,
       "cSipCfgSecondaryRegistrarScheme": cSipCfgSecondaryRegistrarScheme,
       "cSipCfgSecondaryRegistrarExpires": cSipCfgSecondaryRegistrarExpires,
       "cSipCfgSecondaryRegistrarTransport": cSipCfgSecondaryRegistrarTransport,
       "cSipCfgTimer": cSipCfgTimer,
       "cSipCfgTimerTrying": cSipCfgTimerTrying,
       "cSipCfgTimerExpires": cSipCfgTimerExpires,
       "cSipCfgTimerConnect": cSipCfgTimerConnect,
       "cSipCfgTimerDisconnect": cSipCfgTimerDisconnect,
       "cSipCfgTimerPrack": cSipCfgTimerPrack,
       "cSipCfgTimerComet": cSipCfgTimerComet,
       "cSipCfgTimerReliableRsp": cSipCfgTimerReliableRsp,
       "cSipCfgTimerNotify": cSipCfgTimerNotify,
       "cSipCfgTimerRefer": cSipCfgTimerRefer,
       "cSipCfgTimerSessionTimer": cSipCfgTimerSessionTimer,
       "cSipCfgTimerHold": cSipCfgTimerHold,
       "cSipCfgTimerInfo": cSipCfgTimerInfo,
       "cSipCfgTimerConnectionAging": cSipCfgTimerConnectionAging,
       "cSipCfgTimerBufferInvite": cSipCfgTimerBufferInvite,
       "cSipCfgTimerOptions": cSipCfgTimerOptions,
       "cSipCfgTimerkeepaliveActive": cSipCfgTimerkeepaliveActive,
       "cSipCfgTimerKeepaliveDown": cSipCfgTimerKeepaliveDown,
       "cSipCfgRetry": cSipCfgRetry,
       "cSipCfgRetryInvite": cSipCfgRetryInvite,
       "cSipCfgRetryBye": cSipCfgRetryBye,
       "cSipCfgRetryCancel": cSipCfgRetryCancel,
       "cSipCfgRetryRegister": cSipCfgRetryRegister,
       "cSipCfgRetryResponse": cSipCfgRetryResponse,
       "cSipCfgRetryPrack": cSipCfgRetryPrack,
       "cSipCfgRetryComet": cSipCfgRetryComet,
       "cSipCfgRetryReliableRsp": cSipCfgRetryReliableRsp,
       "cSipCfgRetryNotify": cSipCfgRetryNotify,
       "cSipCfgRetryRefer": cSipCfgRetryRefer,
       "cSipCfgRetryInfo": cSipCfgRetryInfo,
       "cSipCfgRetrySubscribe": cSipCfgRetrySubscribe,
       "cSipCfgRetryOptions": cSipCfgRetryOptions,
       "cSipCfgRetryKeepaliveDown": cSipCfgRetryKeepaliveDown,
       "cSipCfgRetryKeepaliveActive": cSipCfgRetryKeepaliveActive,
       "cSipCfgPeer": cSipCfgPeer,
       "cSipCfgPeerTable": cSipCfgPeerTable,
       "cSipCfgPeerEntry": cSipCfgPeerEntry,
       "cSipCfgPeerIndex": cSipCfgPeerIndex,
       "cSipCfgPeerOutSessionTransport": cSipCfgPeerOutSessionTransport,
       "cSipCfgPeerReliable1xxRspStr": cSipCfgPeerReliable1xxRspStr,
       "cSipCfgPeerReliable1xxRspHdr": cSipCfgPeerReliable1xxRspHdr,
       "cSipCfgPeerUrlType": cSipCfgPeerUrlType,
       "cSipCfgPeerSwitchTransEnabled": cSipCfgPeerSwitchTransEnabled,
       "cSipCfgPeerAssertedID": cSipCfgPeerAssertedID,
       "cSipCfgPeerPrivacy": cSipCfgPeerPrivacy,
       "cSipCfgPeerAsymmetricPayload": cSipCfgPeerAsymmetricPayload,
       "cSipCfgPeerLocalHost": cSipCfgPeerLocalHost,
       "cSipCfgPeerResourcePriorityMode": cSipCfgPeerResourcePriorityMode,
       "cSipCfgPeerResourcePriorityName": cSipCfgPeerResourcePriorityName,
       "cSipCfgPeerE911": cSipCfgPeerE911,
       "cSipCfgPeerOptionsPingType": cSipCfgPeerOptionsPingType,
       "cSipCfgPeerOptionsPingInt": cSipCfgPeerOptionsPingInt,
       "cSipCfgPeerClidStrip": cSipCfgPeerClidStrip,
       "cSipCfgPeerClidNetpr": cSipCfgPeerClidNetpr,
       "cSipCfgPeerClidSubName": cSipCfgPeerClidSubName,
       "cSipCfgOutSessionTransport": cSipCfgOutSessionTransport,
       "cSipCfgReliable1xxRspStr": cSipCfgReliable1xxRspStr,
       "cSipCfgReliable1xxRspHdr": cSipCfgReliable1xxRspHdr,
       "cSipCfgUrlType": cSipCfgUrlType,
       "cSipCfgAssertedID": cSipCfgAssertedID,
       "cSipCfgPrivacy": cSipCfgPrivacy,
       "cSipCfgAsymmetricPayload": cSipCfgAsymmetricPayload,
       "cSipCfgLocalHost": cSipCfgLocalHost,
       "cSipCfgE911": cSipCfgE911,
       "cSipCfgOptionsPingInt": cSipCfgOptionsPingInt,
       "cSipCfgClidStrip": cSipCfgClidStrip,
       "cSipCfgClidNetpr": cSipCfgClidNetpr,
       "cSipCfgClidSubName": cSipCfgClidSubName,
       "cSipCfgStatusCauseMap": cSipCfgStatusCauseMap,
       "cSipCfgStatusCauseTable": cSipCfgStatusCauseTable,
       "cSipCfgStatusCauseEntry": cSipCfgStatusCauseEntry,
       "cSipCfgStatusCodeIndex": cSipCfgStatusCodeIndex,
       "cSipCfgPstnCause": cSipCfgPstnCause,
       "cSipCfgStatusCauseStoreStatus": cSipCfgStatusCauseStoreStatus,
       "cSipCfgCauseStatusTable": cSipCfgCauseStatusTable,
       "cSipCfgCauseStatusEntry": cSipCfgCauseStatusEntry,
       "cSipCfgPstnCauseIndex": cSipCfgPstnCauseIndex,
       "cSipCfgStatusCode": cSipCfgStatusCode,
       "cSipCfgCauseStatusStoreStatus": cSipCfgCauseStatusStoreStatus,
       "cSipCfgAaa": cSipCfgAaa,
       "cSipCfgAaaUsername": cSipCfgAaaUsername,
       "cSipCfgVoiceServiceVoip": cSipCfgVoiceServiceVoip,
       "cSipCfgHeaderPassingEnabled": cSipCfgHeaderPassingEnabled,
       "cSipCfgMaxSubscriptionAccept": cSipCfgMaxSubscriptionAccept,
       "cSipCfgMaxSubscriptionOriginate": cSipCfgMaxSubscriptionOriginate,
       "cSipCfgSwitchTransportEnabled": cSipCfgSwitchTransportEnabled,
       "cSipStats": cSipStats,
       "cSipStatsInfo": cSipStatsInfo,
       "cSipStatsInfoTryingIns": cSipStatsInfoTryingIns,
       "cSipStatsInfoTryingOuts": cSipStatsInfoTryingOuts,
       "cSipStatsInfoRingingIns": cSipStatsInfoRingingIns,
       "cSipStatsInfoRingingOuts": cSipStatsInfoRingingOuts,
       "cSipStatsInfoForwardedIns": cSipStatsInfoForwardedIns,
       "cSipStatsInfoForwardedOuts": cSipStatsInfoForwardedOuts,
       "cSipStatsInfoQueuedIns": cSipStatsInfoQueuedIns,
       "cSipStatsInfoQueuedOuts": cSipStatsInfoQueuedOuts,
       "cSipStatsInfoSessionProgIns": cSipStatsInfoSessionProgIns,
       "cSipStatsInfoSessionProgOuts": cSipStatsInfoSessionProgOuts,
       "cSipStatsSuccess": cSipStatsSuccess,
       "cSipStatsSuccessOkIns": cSipStatsSuccessOkIns,
       "cSipStatsSuccessOkOuts": cSipStatsSuccessOkOuts,
       "cSipStatsSuccessAcceptedIns": cSipStatsSuccessAcceptedIns,
       "cSipStatsSuccessAcceptedOuts": cSipStatsSuccessAcceptedOuts,
       "cSipStatsSuccessOkTable": cSipStatsSuccessOkTable,
       "cSipStatsSuccessOkEntry": cSipStatsSuccessOkEntry,
       "cSipStatsSuccessOkMethod": cSipStatsSuccessOkMethod,
       "cSipStatsSuccessOkInbounds": cSipStatsSuccessOkInbounds,
       "cSipStatsSuccessOkOutbounds": cSipStatsSuccessOkOutbounds,
       "cSipStatsRedirect": cSipStatsRedirect,
       "cSipStatsRedirMultipleChoices": cSipStatsRedirMultipleChoices,
       "cSipStatsRedirMovedPerms": cSipStatsRedirMovedPerms,
       "cSipStatsRedirMovedTemps": cSipStatsRedirMovedTemps,
       "cSipStatsRedirSeeOthers": cSipStatsRedirSeeOthers,
       "cSipStatsRedirUseProxys": cSipStatsRedirUseProxys,
       "cSipStatsRedirAltServices": cSipStatsRedirAltServices,
       "cSipStatsRedirMovedTempsIns": cSipStatsRedirMovedTempsIns,
       "cSipStatsRedirMovedTempsOuts": cSipStatsRedirMovedTempsOuts,
       "cSipStatsErrClient": cSipStatsErrClient,
       "cSipStatsClientBadRequestIns": cSipStatsClientBadRequestIns,
       "cSipStatsClientBadRequestOuts": cSipStatsClientBadRequestOuts,
       "cSipStatsClientUnauthorizedIns": cSipStatsClientUnauthorizedIns,
       "cSipStatsClientUnauthorizedOuts": cSipStatsClientUnauthorizedOuts,
       "cSipStatsClientPaymentReqdIns": cSipStatsClientPaymentReqdIns,
       "cSipStatsClientPaymentReqdOuts": cSipStatsClientPaymentReqdOuts,
       "cSipStatsClientForbiddenIns": cSipStatsClientForbiddenIns,
       "cSipStatsClientForbiddenOuts": cSipStatsClientForbiddenOuts,
       "cSipStatsClientNotFoundIns": cSipStatsClientNotFoundIns,
       "cSipStatsClientNotFoundOuts": cSipStatsClientNotFoundOuts,
       "cSipStatsClientMethNotAllowedIns": cSipStatsClientMethNotAllowedIns,
       "cSipStatsClientMethNotAllowedOuts": cSipStatsClientMethNotAllowedOuts,
       "cSipStatsClientNotAcceptableIns": cSipStatsClientNotAcceptableIns,
       "cSipStatsClientNotAcceptableOuts": cSipStatsClientNotAcceptableOuts,
       "cSipStatsClientProxyAuthReqdIns": cSipStatsClientProxyAuthReqdIns,
       "cSipStatsClientProxyAuthReqdOuts": cSipStatsClientProxyAuthReqdOuts,
       "cSipStatsClientReqTimeoutIns": cSipStatsClientReqTimeoutIns,
       "cSipStatsClientReqTimeoutOuts": cSipStatsClientReqTimeoutOuts,
       "cSipStatsClientConflictIns": cSipStatsClientConflictIns,
       "cSipStatsClientConflictOuts": cSipStatsClientConflictOuts,
       "cSipStatsClientGoneIns": cSipStatsClientGoneIns,
       "cSipStatsClientGoneOuts": cSipStatsClientGoneOuts,
       "cSipStatsClientLengthRequiredIns": cSipStatsClientLengthRequiredIns,
       "cSipStatsClientLengthRequiredOuts": cSipStatsClientLengthRequiredOuts,
       "cSipStatsClientReqEntTooLargeIns": cSipStatsClientReqEntTooLargeIns,
       "cSipStatsClientReqEntTooLargeOuts": cSipStatsClientReqEntTooLargeOuts,
       "cSipStatsClientReqURITooLargeIns": cSipStatsClientReqURITooLargeIns,
       "cSipStatsClientReqURITooLargeOuts": cSipStatsClientReqURITooLargeOuts,
       "cSipStatsClientNoSupMediaTypeIns": cSipStatsClientNoSupMediaTypeIns,
       "cSipStatsClientNoSupMediaTypeOuts": cSipStatsClientNoSupMediaTypeOuts,
       "cSipStatsClientBadExtensionIns": cSipStatsClientBadExtensionIns,
       "cSipStatsClientBadExtensionOuts": cSipStatsClientBadExtensionOuts,
       "cSipStatsClientTempNotAvailIns": cSipStatsClientTempNotAvailIns,
       "cSipStatsClientTempNotAvailOuts": cSipStatsClientTempNotAvailOuts,
       "cSipStatsClientCallLegNoExistIns": cSipStatsClientCallLegNoExistIns,
       "cSipStatsClientCallLegNoExistOuts": cSipStatsClientCallLegNoExistOuts,
       "cSipStatsClientLoopDetectedIns": cSipStatsClientLoopDetectedIns,
       "cSipStatsClientLoopDetectedOuts": cSipStatsClientLoopDetectedOuts,
       "cSipStatsClientTooManyHopsIns": cSipStatsClientTooManyHopsIns,
       "cSipStatsClientTooManyHopsOuts": cSipStatsClientTooManyHopsOuts,
       "cSipStatsClientAddrIncompleteIns": cSipStatsClientAddrIncompleteIns,
       "cSipStatsClientAddrIncompleteOuts": cSipStatsClientAddrIncompleteOuts,
       "cSipStatsClientAmbiguousIns": cSipStatsClientAmbiguousIns,
       "cSipStatsClientAmbiguousOuts": cSipStatsClientAmbiguousOuts,
       "cSipStatsClientBusyHereIns": cSipStatsClientBusyHereIns,
       "cSipStatsClientBusyHereOuts": cSipStatsClientBusyHereOuts,
       "cSipStatsClientReqTermIns": cSipStatsClientReqTermIns,
       "cSipStatsClientReqTermOuts": cSipStatsClientReqTermOuts,
       "cSipStatsClientNoAcceptHereIns": cSipStatsClientNoAcceptHereIns,
       "cSipStatsClientNoAcceptHereOuts": cSipStatsClientNoAcceptHereOuts,
       "cSipStatsClientBadEventIns": cSipStatsClientBadEventIns,
       "cSipStatsClientBadEventOuts": cSipStatsClientBadEventOuts,
       "cSipStatsClientSTTooSmallIns": cSipStatsClientSTTooSmallIns,
       "cSipStatsClientSTTooSmallOuts": cSipStatsClientSTTooSmallOuts,
       "cSipStatsClientReqPendingIns": cSipStatsClientReqPendingIns,
       "cSipStatsClientReqPendingOuts": cSipStatsClientReqPendingOuts,
       "cSipStatsErrServer": cSipStatsErrServer,
       "cSipStatsServerIntErrorIns": cSipStatsServerIntErrorIns,
       "cSipStatsServerIntErrorOuts": cSipStatsServerIntErrorOuts,
       "cSipStatsServerNotImplementedIns": cSipStatsServerNotImplementedIns,
       "cSipStatsServerNotImplementedOuts": cSipStatsServerNotImplementedOuts,
       "cSipStatsServerBadGatewayIns": cSipStatsServerBadGatewayIns,
       "cSipStatsServerBadGatewayOuts": cSipStatsServerBadGatewayOuts,
       "cSipStatsServerServiceUnavailIns": cSipStatsServerServiceUnavailIns,
       "cSipStatsServerServiceUnavailOuts": cSipStatsServerServiceUnavailOuts,
       "cSipStatsServerGatewayTimeoutIns": cSipStatsServerGatewayTimeoutIns,
       "cSipStatsServerGatewayTimeoutOuts": cSipStatsServerGatewayTimeoutOuts,
       "cSipStatsServerBadSipVersionIns": cSipStatsServerBadSipVersionIns,
       "cSipStatsServerBadSipVersionOuts": cSipStatsServerBadSipVersionOuts,
       "cSipStatsServerPrecondFailureIns": cSipStatsServerPrecondFailureIns,
       "cSipStatsServerPrecondFailureOuts": cSipStatsServerPrecondFailureOuts,
       "cSipStatsGlobalFail": cSipStatsGlobalFail,
       "cSipStatsGlobalBusyEverywhereIns": cSipStatsGlobalBusyEverywhereIns,
       "cSipStatsGlobalBusyEverywhereOuts": cSipStatsGlobalBusyEverywhereOuts,
       "cSipStatsGlobalDeclineIns": cSipStatsGlobalDeclineIns,
       "cSipStatsGlobalDeclineOuts": cSipStatsGlobalDeclineOuts,
       "cSipStatsGlobalNotAnywhereIns": cSipStatsGlobalNotAnywhereIns,
       "cSipStatsGlobalNotAnywhereOuts": cSipStatsGlobalNotAnywhereOuts,
       "cSipStatsGlobalNotAcceptableIns": cSipStatsGlobalNotAcceptableIns,
       "cSipStatsGlobalNotAcceptableOuts": cSipStatsGlobalNotAcceptableOuts,
       "cSipStatsTraffic": cSipStatsTraffic,
       "cSipStatsTrafficInviteIns": cSipStatsTrafficInviteIns,
       "cSipStatsTrafficInviteOuts": cSipStatsTrafficInviteOuts,
       "cSipStatsTrafficAckIns": cSipStatsTrafficAckIns,
       "cSipStatsTrafficAckOuts": cSipStatsTrafficAckOuts,
       "cSipStatsTrafficByeIns": cSipStatsTrafficByeIns,
       "cSipStatsTrafficByeOuts": cSipStatsTrafficByeOuts,
       "cSipStatsTrafficCancelIns": cSipStatsTrafficCancelIns,
       "cSipStatsTrafficCancelOuts": cSipStatsTrafficCancelOuts,
       "cSipStatsTrafficOptionsIns": cSipStatsTrafficOptionsIns,
       "cSipStatsTrafficOptionsOuts": cSipStatsTrafficOptionsOuts,
       "cSipStatsTrafficRegisterIns": cSipStatsTrafficRegisterIns,
       "cSipStatsTrafficRegisterOuts": cSipStatsTrafficRegisterOuts,
       "cSipStatsTrafficCometIns": cSipStatsTrafficCometIns,
       "cSipStatsTrafficCometOuts": cSipStatsTrafficCometOuts,
       "cSipStatsTrafficPrackIns": cSipStatsTrafficPrackIns,
       "cSipStatsTrafficPrackOuts": cSipStatsTrafficPrackOuts,
       "cSipStatsTrafficReferIns": cSipStatsTrafficReferIns,
       "cSipStatsTrafficReferOuts": cSipStatsTrafficReferOuts,
       "cSipStatsTrafficNotifyIns": cSipStatsTrafficNotifyIns,
       "cSipStatsTrafficNotifyOuts": cSipStatsTrafficNotifyOuts,
       "cSipStatsTrafficInfoIns": cSipStatsTrafficInfoIns,
       "cSipStatsTrafficInfoOuts": cSipStatsTrafficInfoOuts,
       "cSipStatsTrafficSubscribeIns": cSipStatsTrafficSubscribeIns,
       "cSipStatsTrafficSubscribeOuts": cSipStatsTrafficSubscribeOuts,
       "cSipStatsTrafficUpdateIns": cSipStatsTrafficUpdateIns,
       "cSipStatsTrafficUpdateOuts": cSipStatsTrafficUpdateOuts,
       "cSipStatsRetry": cSipStatsRetry,
       "cSipStatsRetryInvites": cSipStatsRetryInvites,
       "cSipStatsRetryByes": cSipStatsRetryByes,
       "cSipStatsRetryCancels": cSipStatsRetryCancels,
       "cSipStatsRetryRegisters": cSipStatsRetryRegisters,
       "cSipStatsRetryResponses": cSipStatsRetryResponses,
       "cSipStatsRetryPracks": cSipStatsRetryPracks,
       "cSipStatsRetryComets": cSipStatsRetryComets,
       "cSipStatsRetryReliable1xxRsps": cSipStatsRetryReliable1xxRsps,
       "cSipStatsRetryNotifys": cSipStatsRetryNotifys,
       "cSipStatsRetryRefers": cSipStatsRetryRefers,
       "cSipStatsRetryInfo": cSipStatsRetryInfo,
       "cSipStatsRetrySubscribe": cSipStatsRetrySubscribe,
       "cSipStatsRetryOptions": cSipStatsRetryOptions,
       "cSipStatsMisc": cSipStatsMisc,
       "cSipStatsMisc3xxMappedTo4xxRsps": cSipStatsMisc3xxMappedTo4xxRsps,
       "cSipStatsConnection": cSipStatsConnection,
       "cSipStatsConnTCPSendFailures": cSipStatsConnTCPSendFailures,
       "cSipStatsConnUDPSendFailures": cSipStatsConnUDPSendFailures,
       "cSipStatsConnTCPRemoteClosures": cSipStatsConnTCPRemoteClosures,
       "cSipStatsConnUDPCreateFailures": cSipStatsConnUDPCreateFailures,
       "cSipStatsConnTCPCreateFailures": cSipStatsConnTCPCreateFailures,
       "cSipStatsConnUDPInactiveTimeouts": cSipStatsConnUDPInactiveTimeouts,
       "cSipStatsConnTCPInactiveTimeouts": cSipStatsConnTCPInactiveTimeouts,
       "cSipStatsActiveUDPConnections": cSipStatsActiveUDPConnections,
       "cSipStatsActiveTCPConnections": cSipStatsActiveTCPConnections,
       "cSipStatsActiveTLSConnections": cSipStatsActiveTLSConnections,
       "cSipStatsConnTLSCreateFailures": cSipStatsConnTLSCreateFailures,
       "cSipStatsConnTLSSendFailures": cSipStatsConnTLSSendFailures,
       "cSipStatsConnTLSInactiveTimeouts": cSipStatsConnTLSInactiveTimeouts,
       "cSipStatsConnTLSRemoteClosures": cSipStatsConnTLSRemoteClosures,
       "ciscoSipUaMIBNotificationPrefix": ciscoSipUaMIBNotificationPrefix,
       "ciscoSipUaMIBNotifications": ciscoSipUaMIBNotifications,
       "ciscoSipUaMIBConformance": ciscoSipUaMIBConformance,
       "ciscoSipUaMIBCompliances": ciscoSipUaMIBCompliances,
       "ciscoSipCompliance": ciscoSipCompliance,
       "ciscoSipComplianceRev1": ciscoSipComplianceRev1,
       "ciscoSipComplianceRev2": ciscoSipComplianceRev2,
       "ciscoSipComplianceRev3": ciscoSipComplianceRev3,
       "ciscoSipComplianceRev4": ciscoSipComplianceRev4,
       "ciscoSipComplianceRev5": ciscoSipComplianceRev5,
       "ciscoSipComplianceRev6": ciscoSipComplianceRev6,
       "ciscoSipUaMIBGroups": ciscoSipUaMIBGroups,
       "ciscoSipBaseConfigGroup": ciscoSipBaseConfigGroup,
       "ciscoSipTimerConfigGroup": ciscoSipTimerConfigGroup,
       "ciscoSipRetryConfigGroup": ciscoSipRetryConfigGroup,
       "ciscoSipStatsInfoStatusCodesGroup": ciscoSipStatsInfoStatusCodesGroup,
       "ciscoSipStatsSuccessStatusCodesGroup": ciscoSipStatsSuccessStatusCodesGroup,
       "ciscoSipStatsRedirStatusCodesGroup": ciscoSipStatsRedirStatusCodesGroup,
       "ciscoSipStatsClientStatusCodesGroup": ciscoSipStatsClientStatusCodesGroup,
       "ciscoSipStatsServerStatusCodesGroup": ciscoSipStatsServerStatusCodesGroup,
       "ciscoSipStatsGlobalStatusCodesGroup": ciscoSipStatsGlobalStatusCodesGroup,
       "ciscoSipTrafficStatsGroup": ciscoSipTrafficStatsGroup,
       "ciscoSipRetryStatsGroup": ciscoSipRetryStatsGroup,
       "ciscoSipBaseConfigGroupRev1": ciscoSipBaseConfigGroupRev1,
       "ciscoSipTimerConfigGroupRev1": ciscoSipTimerConfigGroupRev1,
       "ciscoSipRetryConfigGroupRev1": ciscoSipRetryConfigGroupRev1,
       "ciscoSipTrafficStatsGroupRev1": ciscoSipTrafficStatsGroupRev1,
       "ciscoSipStatsServerStatusCodesGroupRev1": ciscoSipStatsServerStatusCodesGroupRev1,
       "ciscoSipRetryStatsGroupRev1": ciscoSipRetryStatsGroupRev1,
       "ciscoSipStatsClientStatusCodesGroupRev1": ciscoSipStatsClientStatusCodesGroupRev1,
       "ciscoSipCfgPeerGroup": ciscoSipCfgPeerGroup,
       "ciscoSipBaseConfigGroupRev2": ciscoSipBaseConfigGroupRev2,
       "ciscoSipStatusCauseMapGroup": ciscoSipStatusCauseMapGroup,
       "ciscoSipTrafficStatsGroupRev2": ciscoSipTrafficStatsGroupRev2,
       "ciscoSipStatsSuccessStatusCodesGroupRev1": ciscoSipStatsSuccessStatusCodesGroupRev1,
       "ciscoSipTimerConfigGroupRev2": ciscoSipTimerConfigGroupRev2,
       "ciscoSipRetryConfigGroupRev2": ciscoSipRetryConfigGroupRev2,
       "ciscoSipRetryStatsGroupRev2": ciscoSipRetryStatsGroupRev2,
       "ciscoSipCfgAaaGroup": ciscoSipCfgAaaGroup,
       "ciscoSipStatsClientStatusCodesGroupRev2": ciscoSipStatsClientStatusCodesGroupRev2,
       "ciscoSipStatsRedirStatusCodesGroupRev1": ciscoSipStatsRedirStatusCodesGroupRev1,
       "ciscoSipTimerConfigGroupRev3": ciscoSipTimerConfigGroupRev3,
       "ciscoSipRetryConfigGroupRev3": ciscoSipRetryConfigGroupRev3,
       "ciscoSipRetryStatsGroupRev3": ciscoSipRetryStatsGroupRev3,
       "ciscoSipStatsSuccessStatusCodesGroupRev2": ciscoSipStatsSuccessStatusCodesGroupRev2,
       "ciscoSipBaseConfigGroupRev3": ciscoSipBaseConfigGroupRev3,
       "ciscoSipStatsClientStatusCodesGroupRev3": ciscoSipStatsClientStatusCodesGroupRev3,
       "ciscoSipStatsMiscGroup": ciscoSipStatsMiscGroup,
       "ciscoSipBaseIOSConfigGroup": ciscoSipBaseIOSConfigGroup,
       "ciscoSipTrafficStatsGroupRev3": ciscoSipTrafficStatsGroupRev3,
       "ciscoSipStatsRedirStatusCodesGroupRev2": ciscoSipStatsRedirStatusCodesGroupRev2,
       "ciscoSipTimerConfigGroupRev4": ciscoSipTimerConfigGroupRev4,
       "ciscoSipRetryStatsGroupRev4": ciscoSipRetryStatsGroupRev4,
       "ciscoSipBaseIOSConfigGroupRev1": ciscoSipBaseIOSConfigGroupRev1,
       "ciscoSipStatsClientStatusCodesGroupRev4": ciscoSipStatsClientStatusCodesGroupRev4,
       "ciscoSipRetryConfigGroupRev4": ciscoSipRetryConfigGroupRev4,
       "ciscoSipCfgPeerGroupRev1": ciscoSipCfgPeerGroupRev1,
       "ciscoSipCfgVoiceServiceVoipGroup": ciscoSipCfgVoiceServiceVoipGroup,
       "ciscoSipStatsConnectionGroup": ciscoSipStatsConnectionGroup,
       "ciscoSipCfgPeerGroupRev2": ciscoSipCfgPeerGroupRev2,
       "ciscoSipBaseIOSConfigGroupRev2": ciscoSipBaseIOSConfigGroupRev2,
       "ciscoSipTimerConfigGroupRev5": ciscoSipTimerConfigGroupRev5,
       "ciscoSipRetryStatsGroupRev5": ciscoSipRetryStatsGroupRev5,
       "ciscoSipStatsConnectionGroupRev1": ciscoSipStatsConnectionGroupRev1}
)
